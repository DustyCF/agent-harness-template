---
id: MEM-20261130-03
type: lesson
domains: [ue-dev]
task-context: 把"这个项目怎么编译"写进项目级 AGENTS.md，并验证命令可用
date: 2026-11-30
status: active
keywords: UE 编译, Build.bat, UnrealBuildTool, UBT, Target.cs, -WaitMutex, UnrealSharp 胶水, dotnet publish, 编译验证
effectiveness: []
---

# UE 项目的验证命令从 Target.cs 推导，并用实跑证明，别照抄记忆里的模板

## 情境
项目级 `AGENTS.md` 需要一条确凿的编译命令，否则"完成前验证"会退化成人工检查。一开始只想从经验里写一条 Build.bat 命令，后来改为从项目文件推导。

## 结论
- 目标名与配置从 `Source/*.Target.cs` 读：本机由此得到 `MOBA_DemoEditor`（`TargetType.Editor`、`BuildSettingsVersion.V6`、`IncludeOrderVersion Unreal5_7`）。
- 命令形态：`"<引擎>\Engine\Build\BatchFiles\Build.bat" <Target> Win64 Development -Project="<...>.uproject" -WaitMutex`。
- UnrealSharp 项目里这条命令会**连带**跑 C# 侧：生成 C# 绑定约 233ms，并对所有插件与主工程的 csproj 执行 `dotnet publish`，产物进 `Binaries\Managed\net10.0\`。所以改 C# 脚本用同一条命令即可验证，不必单独调 dotnet。
- 输出里的 `CS0169 从不使用字段` 是 UnrealSharp 生成胶水的固有告警，不是业务代码问题，不要为此改代码。
- 编译前确认编辑器已退出，否则 DLL 被占用会链接失败。
- 本机实跑证据：`Result: Succeeded`，6 个 action，39.55 秒，含 UHT 与 5 个模块链接。

## 如何应用
换项目或换机器，先读 `Source/*.Target.cs` 与 `.uproject` 推命令，再跑一次拿 `Result: Succeeded` 作为基线；不要用记忆里的旧模板命令直接断言"能编译"。
