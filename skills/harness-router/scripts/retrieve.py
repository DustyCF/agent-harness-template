#!/usr/bin/env python3
"""harness-router 双轨记忆检索：BM25 字面 + 可选本地向量语义，混合评分。

零强制依赖（仅标准库）。安装 sentence-transformers 且配置 T2V_MODEL 后启用向量轨道。
失败降级链：双轨 → BM25-only → (脚本失败时由调用方退回 grep)。
索引文件 memory/.index.jsonl 不入 git，可随时 --rebuild 重建。
2026-08-19 控制器裁决：索引保留 text 供 BM25 打分；输出裁剪为 6 键。
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

# Windows 管道输出默认用本地代码页，强制 UTF-8 保证跨工具确定性（Python 3.7+）
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

MEMORY_DIR = Path(__file__).resolve().parents[3] / "memory"
INDEX_FILE = MEMORY_DIR / ".index.jsonl"
CARD_DIRS = ["judgment", "lessons", "decisions", "preferences"]
T2V_MODEL = "shibing624/text2vec-base-chinese"  # ~400MB，中英文，CPU 可跑；改 None 关闭向量轨道

BM25_K1, BM25_B = 1.5, 0.75
VECTOR_WEIGHT = 0.5  # 混合评分：BM25 与向量各占一半


def tokenize(text: str) -> list[str]:
    """英文按词、中文按字符二元组（零依赖的中文友好分词）。"""
    text = text.lower()
    words = re.findall(r"[a-z0-9]+", text)
    cjk = [c for c in text if "\u4e00" <= c <= "\u9fff"]
    bigrams = [a + b for a, b in zip(cjk, cjk[1:])]
    return words + bigrams


def parse_card(path: Path) -> dict | None:
    """解析记忆卡：frontmatter 关键字段 + 标题 + 正文。返回 None 表示格式不符，跳过。"""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None
    fm_raw, body = m.group(1), m.group(2)
    def field(name: str) -> str:
        fm = re.search(rf"^{name}:\s*(.+)$", fm_raw, re.M)
        return fm.group(1).strip() if fm else ""
    title_m = re.search(r"^#\s+(.+)$", body, re.M)
    return {
        "id": field("id"),
        "type": field("type"),
        "domains": [d.strip() for d in field("domains").strip("[]").split(",") if d.strip()],
        "status": field("status") or "active",
        "keywords": field("keywords"),
        "title": title_m.group(1).strip() if title_m else path.stem,
        "text": body,
        "path": str(path),
    }


def iter_cards() -> list[dict]:
    cards = []
    for d in CARD_DIRS:
        folder = MEMORY_DIR / d
        if folder.exists():
            cards += [c for c in (parse_card(p) for p in folder.glob("*.md")) if c]
    return cards


# ---------- BM25 ----------

class BM25:
    def __init__(self, docs: list[list[str]]):
        self.docs = docs
        self.n = len(docs)
        self.avgdl = sum(len(d) for d in docs) / max(self.n, 1)
        self.df: dict[str, int] = {}
        for d in docs:
            for t in set(d):
                self.df[t] = self.df.get(t, 0) + 1

    def score(self, query: list[str], idx: int) -> float:
        doc = self.docs[idx]
        tf: dict[str, int] = {}
        for t in doc:
            tf[t] = tf.get(t, 0) + 1
        s = 0.0
        for t in query:
            if t not in self.df:
                continue
            idf = math.log(1 + (self.n - self.df[t] + 0.5) / (self.df[t] + 0.5))
            f = tf.get(t, 0)
            s += idf * f * (BM25_K1 + 1) / (f + BM25_K1 * (1 - BM25_B + BM25_B * len(doc) / self.avgdl))
        return s


# ---------- 向量轨道（可选） ----------

def embed_texts(texts: list[str]) -> list[list[float]] | None:
    """本地 embedding；不可用时返回 None，调用方降级 BM25-only。"""
    if T2V_MODEL is None:
        return None
    try:
        from sentence_transformers import SentenceTransformer  # type: ignore
    except ImportError:
        return None
    try:
        model = SentenceTransformer(T2V_MODEL)
        return model.encode(texts, normalize_embeddings=True).tolist()
    except Exception:
        return None


def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


# ---------- 命令 ----------

def cmd_rebuild() -> int:
    cards = iter_cards()
    embs = embed_texts([c["title"] + "\n" + c["keywords"] + "\n" + c["text"][:800] for c in cards])
    with INDEX_FILE.open("w", encoding="utf-8") as f:
        for i, c in enumerate(cards):
            rec = dict(c)
            # 裁决 1：不 pop("text")——索引保留正文供 BM25 打分
            if embs:
                rec["embedding"] = embs[i]
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(f"rebuilt: {len(cards)} cards -> {INDEX_FILE}", file=sys.stderr)
    return 0


def cmd_query(query: str, domains: list[str], top: int) -> int:
    if not INDEX_FILE.exists():
        print("index missing: run retrieve.py --rebuild first (or fall back to grep)", file=sys.stderr)
        return 2
    records = [json.loads(line) for line in INDEX_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    # 只有 active 与 task-open 参与检索；superseded 不参与
    records = [r for r in records if r.get("status", "active").split()[0] in ("active", "task-open")]
    records = [r for r in records if not domains or set(r.get("domains", [])) & set(domains)]
    if not records:
        return 0
    bm25 = BM25([tokenize(r["title"] + " " + r.get("keywords", "") + " " + r.get("text", "")) for r in records])
    q_tokens = tokenize(query)
    bm25_scores = [bm25.score(q_tokens, i) for i in range(len(records))]
    q_emb = embed_texts([query])
    vec_scores = None
    if q_emb and all("embedding" in r for r in records):
        vec_scores = [cosine(q_emb[0], r["embedding"]) for r in records]

    def norm(xs: list[float]) -> list[float]:
        mx, mn = max(xs), min(xs)
        return [(x - mn) / (mx - mn) if mx > mn else 0.0 for x in xs]

    nb = norm(bm25_scores)
    for i, r in enumerate(records):
        score = (1 - VECTOR_WEIGHT) * nb[i]
        if vec_scores is not None:
            score += VECTOR_WEIGHT * norm(vec_scores)[i]
        r["score"] = round(score, 4)
        # 裁决 2：输出裁剪为接口规定的 6 键
        r.pop("embedding", None)
        r.pop("text", None)
        r.pop("type", None)
        r.pop("keywords", None)
    records.sort(key=lambda r: -r["score"])
    for r in records[:top]:
        print(json.dumps(r, ensure_ascii=False))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild", action="store_true")
    ap.add_argument("--query")
    ap.add_argument("--domains", default="")
    ap.add_argument("--top", type=int, default=5)
    args = ap.parse_args()
    try:
        if args.rebuild:
            return cmd_rebuild()
        if args.query:
            domains = [d.strip() for d in args.domains.split(",") if d.strip()]
            return cmd_query(query=args.query, domains=domains, top=args.top)
        ap.print_help()
        return 3
    except Exception as exc:  # 任何失败让调用方降级 grep
        print(f"error: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
