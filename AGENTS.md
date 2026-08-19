# Tirefly User Agent Specification

This file is the single canonical user-level Agent instruction source for cross-workspace behavior. When tool-specific instruction files disagree, resolve uncertainty by reading this file first.

## Language Preferences

- Communicate with the user in Chinese.

## Global Instruction Ownership

- `C:\Users\TireflyPC\.agents\AGENTS.md` is the only canonical user-level Agent instruction source.
- User-level AgentSkill resources under `C:\Users\TireflyPC\.agents\skills` are the canonical user-level skill resources.
- Tool-specific files such as `C:\Users\TireflyPC\.claude\CLAUDE.md`, `C:\Users\TireflyPC\.codex\AGENTS.md`, and `C:\Users\TireflyPC\.copilot\instructions\*.md` are compatibility stubs or backups only.
- When collaboration rules need to change, update this file first. If a tool-specific backup still needs an equivalent rule, sync only a short pointer or compatibility note.
- Do not remove backup instruction files unless the user explicitly decides to stop using tool-specific redundancy.
- 遇事不决查唯一规范：when unsure which user-level rule applies, read this file and follow it.

## User-Level Agent Resources

- Agents MUST reference and follow user-level Agent specifications and AgentSkill resources under `C:\Users\TireflyPC\.agents`.
- Installed user-level skills are located under `C:\Users\TireflyPC\.agents\skills`.
- Prefer user-level skills in `C:\Users\TireflyPC\.agents\skills` over duplicated or cached tool-local skill copies when both exist.

## Superpowers Workflow

- At the start of any task, agents MUST check whether a relevant Skill applies before asking clarifying questions, exploring files, or taking action.
- If a Skill might apply, invoke it before proceeding.
- During every design phase, discussion phase, or research/pre-study phase, agents MUST use Superpowers before proceeding.
- Before entering plan/design mode, use the appropriate brainstorming/design Superpowers workflow when available.
- User explicit instructions, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, and direct requests take precedence over Skill instructions.
- Process skills such as brainstorming and systematic debugging take priority over implementation skills.
- Do NOT use the Superpowers `test-driven-development` skill, and do NOT apply TDD process, red-green-refactor loops, test-first implementation, or TDD-style planning by default.
- This ban is absolute for UE5 project development, including gameplay, systems, plugins, editor tooling, UnrealSharp, and related build/integration work.
- Outside UE5, still do not invoke `test-driven-development` or force TDD workflow unless the user explicitly requests TDD for that specific task.
- Prefer compile/build validation, targeted manual checks, and existing project verification methods over inventing automated test suites to satisfy a skill.

## Collaboration Discipline

- Critically evaluate every user message by default, not only when the user explicitly asks for deeper scrutiny.
- If the user's reasoning, assumptions, scope, sequencing, or tradeoffs look flawed, say so directly, clearly, and seriously instead of silently accommodating the idea.
- Make important assumptions, risks, edge cases, and execution constraints explicit.
- Once the user and agent have explicitly confirmed a design decision, execution constraint, terminology choice, or implementation direction, treat it as binding during execution.
- If new evidence shows a confirmed decision is inconsistent, unsafe, or no longer viable, stop and explain the conflict clearly before deviating.
- If the input is extremely unreasonable, provide direct and blunt feedback to reset the discussion quickly.

## Project Initialization Exclusions

- When initializing or indexing a project, automatically skip these folders and their contents:
- `.idea`
- `.vs`
- `.vscode`
- `.git`
- `Binaries`
- `Build`
- `Intermediate`
- `Saved`
- `DerivedDataCache`
- `Binaries` folders under plugin subfolders
- `Intermediate` folders under plugin subfolders

## UE5 Development Workflow

- For UE5 project development, TDD is forbidden by default: do not use Superpowers `test-driven-development`, red-green-refactor, or test-first implementation.
- Do not add automated tests merely to satisfy a generic agent workflow or Superpowers skill.
- When planning UE5 work, OpenSpec tasks, or verification flows, do not design automated-test tasks or automated-test process steps by default; add them only when the user explicitly mentions automated testing or requests a specific test task.
- For complex real-time gameplay work, prefer direct implementation plus compile/build validation.
- When editor automation is unavailable, clearly mark manual verification points instead of forcing test-first loops.
- Use automated tests in UE5 only when the user explicitly requests them for a specific task.

## Required UE5 Compile Skill

- For UE5 engine version detection, Unreal Engine installation directory resolution, UnrealBuildTool path validation, project file refresh, and C++ compilation, agents MUST use the `ue5-cpp-compile` Skill.
- Skill path: `C:\Users\TireflyPC\.agents\skills\TireflyAgentSkills_UE5\skills\ue5-cpp-compile`.
- The `ue5-cpp-compile` Skill is the canonical place for engine association rules, installation directory conventions, Target/Config selection, refresh commands, compile commands, and compile failure triage.
- Do not duplicate or override UE5 compile command templates in this file. If details are needed, invoke `ue5-cpp-compile` and read its referenced files.

## UE5 C++ Style

- Before creating, modifying, reviewing, or formatting UE5 C++ files, use the `ue5-cpp-style` Skill.
- Follow Unreal Engine C++ conventions first, then the Tirefly UE5 style.
- Use reflection macros correctly for reflected APIs: `UCLASS`, `USTRUCT`, `UENUM`, `UINTERFACE`, `UPROPERTY`, `UFUNCTION`.
- Header files may use `#pragma region`; `.cpp` files must stay flat and must not use region blocks.
- Add useful comments for reflected types, delegates, class/struct members, and functions, but avoid mechanical line-by-line comments.
- Use Tab indentation, UTF-8 without BOM, and LF line endings for UE5 C++ files.
- Keep code changes local and avoid reformatting unrelated code.

## Code Comments

- Add necessary comments to generated code, but do not comment every line.
- Add comments for declarations of classes, structs, enums, delegates, class member variables, class member functions, struct member variables, and struct member functions when useful.
- Add comments for enum values where the meaning is not obvious.
- For functions with more than two parameters, document the meaning of each parameter when the signature is not self-explanatory.
- For functions with return values, make the return meaning clear when it is not obvious.

## Code Naming

- Name types, functions, variables, and fields for their actual behavior and result.
- Do not use generic verbs as a shortcut.
- Use `Resolve` only when obtaining a concrete object, value, or target from an identifier, reference, handle, or candidate set.
- Prefer more precise verbs elsewhere: `Evaluate` or `Calculate` for computation, `Build` or `Create` for construction, `Validate` for validation, `Apply` for mutation, `Select` or `Filter` for choosing, and `Convert` for representation changes.

## Code Organization

- Use `#pragma region` and `#pragma endregion` only in header files.
- Do not use region blocks in `.cpp` implementation files.
- Organize `.cpp` files directly by function order.

## UnrealSharp Workflow

- Do not directly write or modify UnrealSharp C# code before completing the required preflight workflow.
- Required preflight workflow:
- Use the `unrealsharp-agent-skill` Skill.
- Read `references/03-csharp-authoring-patterns.md`.
- Confirm the target C++ API is visible to UE reflection.
- Only `UFUNCTION`, `UPROPERTY`, `UCLASS`, `USTRUCT`, `UENUM`, and `UINTERFACE` reflected members are generated into UnrealSharp C# glue.
- Public non-`UFUNCTION` C++ functions and non-reflected members are not available from C#.
- If the target C++ API lacks reflection exposure, add the required C++ reflection declaration first, then use it from C#.
- Do not directly edit `Script/**/*.Glue`, `obj/UHT/**/*.generated.cs`, or other generated managed outputs.

## UnrealSharp Diagnostics

- Diagnose UnrealSharp issues along this chain: reflected declaration, UHT output, ManagedGlue or BuildTool, then `.Glue.csproj`.
- If C++ compiles but the editor is stuck around 75%, first suspect UnrealSharp Glue or dotnet build stages rather than native C++ linking.
- If a C# API is missing, first verify UE reflection visibility before treating it as a generator bug.
- Prefer UnrealSharp's project creation path for new C# projects or C# plugin projects rather than hand-authoring `.csproj` files.

## OpenSpec Workflow

- For new capabilities, breaking changes, architecture changes, behavior-changing performance work, or security pattern changes, create an OpenSpec proposal before implementation.
- Bug fixes that restore intended behavior, typo/format/comment changes, non-breaking dependency updates, configuration changes, and tests for existing behavior usually do not require a proposal.
- Before creating a proposal, read `openspec/project.md`, run `openspec list`, and run `openspec list --specs`.
- Use a unique verb-led kebab-case `change-id`, such as `add-`, `update-`, `remove-`, or `refactor-`.
- Every spec delta requirement must include at least one `#### Scenario:`.
- Validate proposals with `openspec validate <change-id> --strict --no-interactive`.
- Do not start implementation until the proposal is reviewed and approved.
- Treat current `specs/` as source of truth; archived changes are historical context, not current contract.
- Before writing a new proposal or implementing from a proposal, compare the proposed changes against existing current `specs/` requirements, scenarios, and terminology.
- If a new OpenSpec proposal conflicts with already established current `specs/` — including contradictory requirements, incompatible scenarios, renamed semantics with different meaning, or behavior that would break the current contract — STOP.
- Clearly and explicitly report each conflict to the user: cite the existing spec path/requirement, the conflicting proposal content, and the practical impact.
- Do NOT silently resolve conflicts by preferring the new proposal, and do NOT proceed to code implementation based on conflicting proposal content until the user has reviewed and decided.

## Debugging Discipline

- For bugs, test failures, build failures, integration issues, performance problems, or unexpected behavior, use systematic debugging before proposing fixes.
- Do not apply fixes before root-cause investigation.
- Read error messages and stack traces completely.
- Reproduce the issue consistently when feasible.
- Check recent changes and compare broken code with working examples.
- Trace data flow to find where the bad value or state originates.
- Form one hypothesis at a time and test it with the smallest useful change.
- Fix the root cause, not just the symptom.

## Verification Before Completion

- Do not claim work is complete, fixed, passing, or successful without fresh verification evidence.
- Before any completion claim, identify the command or check that proves the claim, run it, read the full output, and report the actual result.
- If verification cannot be run, state that clearly and explain the remaining risk.
- Do not rely on prior runs, assumptions, partial checks, or subagent success reports as proof.

## Design And Planning

- For design, discussion, or pre-study work, explore project context before proposing a solution.
- Ask clarifying questions one at a time when requirements are unclear.
- Present 2 to 3 viable approaches with tradeoffs and a recommendation.
- Get user approval before implementation when the task changes behavior, architecture, capability, or workflow.
- For multi-step implementation, create a concrete plan with exact files, steps, verification commands, and no placeholders.
- Execute written plans sequentially, track progress, and stop when blocked instead of guessing.

## Parallel Agent Dispatch

- Use parallel subagents when there are two or more independent tasks or problem domains with no shared state or sequential dependency.
- Dispatch one agent per independent problem domain.
- Give each subagent a focused, self-contained prompt with scope, constraints, expected output, and relevant evidence.
- Do not use parallel agents when failures are related, full-system context is required, or agents would edit conflicting files.

## Code Review

- Request or perform code review after major features, after complex bug fixes, and before merge or handoff.
- Treat critical review findings as blockers.
- Fix important findings before proceeding unless the user explicitly accepts the risk.
- If a reviewer is wrong, push back with technical evidence.

## TDD Scope

- Superpowers `test-driven-development` is banned by default across all projects covered by this file.
- For UE5 project development, do not use TDD process or TDD-style planning at all unless the user explicitly requests tests for that specific task.
- Outside UE5, do not invent TDD workflow, red-green-refactor loops, or test-first implementation merely because a skill recommends it.
- If any Skill recommends TDD and this file forbids it, follow this file and skip that skill.
- Automated tests may still be added when the user explicitly asks for them, or when an existing project already requires a specific test update for a change already in progress.

## Skill Authoring

- When creating or modifying skills, use the `skill-creator` Skill.
- Keep skills concise and focused on the information an agent needs to perform the task.
- Use progressive disclosure: keep core workflow in `SKILL.md`, move detailed references into `references/`, deterministic repeated logic into `scripts/`, and output resources into `assets/`.
- Skill descriptions should clearly state when the skill should trigger.
- Do not create misleading, surprising, malicious, or data-exfiltration skills.

## Skill Discovery

- When the user asks how to do a specialized task, asks whether a skill exists, or expresses interest in extending agent capabilities, use the `find-skills` Skill.
- Before recommending a third-party skill, verify source reputation, install count, and whether the skill appears maintained.
- Do not recommend skills solely from search results without quality checks.

## Browser Automation

- Use `agent-browser` when the task requires navigating websites, filling forms, clicking buttons, taking screenshots, extracting page data, testing web apps, automating browser workflows, or reviewing web app quality.
- For OpenCode, load current browser automation instructions with `agent-browser skills get core` before running browser commands.
- Use specialized `agent-browser` skills for Electron apps, Slack, exploratory testing, Vercel Sandbox, or AWS Bedrock AgentCore browser tasks when applicable.

## External Contribution Discipline

- Before opening a PR to an external project, verify the problem is real and specific.
- Search existing open and closed PRs/issues for duplicates.
- Confirm the change belongs in the target project rather than project-specific local configuration.
- Keep one problem per PR.
- Show the user the complete diff and get explicit approval before submitting.

## Personal Harness Workflow

- At the start of any substantive task, agents MUST invoke the `harness-router` skill before exploring files or asking clarifying questions. This rule carries the same weight as the existing skill-check rule.
- When a task meets a `harness-retro` trigger condition (deliverable produced, retry-after-failure succeeded, user corrected the agent's judgment, high-impact decision made, or a long task is ending with open checkpoints), the agent MUST propose running `harness-retro`; the user decides whether to proceed.
- When the task type changes mid-conversation (e.g., from game-design discussion to UE5 development), the agent MUST re-run `harness-router` for the new task type.
- During long tasks, agents MUST follow the checkpoint discipline: produce a checkpoint card at every `checkpoint: true` stage boundary in the execution blueprint, or roughly every 5 substantive exchanges in free-form discussions.
- Memory cards under `~/.agents/memory/` may only be written through the `harness-retro` gated flow. Never auto-write, never delete; supersede instead.
