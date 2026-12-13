# What's New Digest

Daily digest of AI/Claude tooling advances and vetted GitHub repos. Newest entry first. Maintained by a scheduled routine.

## 2026-12-13 (AKD)

- **Audio and Video Understanding in GPT-6.3 Astra** (Top pick; model_release; youtube) - This matters because GPT-6.3 Astra adds native audio and video understanding to the Codex, Responses, and Agents APIs, so you can evaluate it as a multimodal input for agent workflows.
  - Link: https://www.youtube.com/watch?v=DGDYHz6j2-8
  - Also covered by: [Introducing GPT-6.3 Astra](https://www.youtube.com/watch?v=DqJv5m-Tr6s) (youtube)
  - Also covered by: [GPT-6.3 Astra made this entire video](https://www.youtube.com/watch?v=i-dwTuumiPA) (youtube)
  - Also covered by: [GPT-6.3 Astra at work](https://www.youtube.com/watch?v=jgPRijtENYI) (youtube)
  - Also covered by: [GPT-6.3 Astra can perceive motion and sound directly.](https://www.youtube.com/watch?v=0WppbTW8nb4) (youtube)
  - Also covered by: [I did some early testing and GPT-6.3 Astra is a big improvement in steerability over GPT-6.2 & is f…](https://x.com/emollick/status/2131471744556802165) (x)

- **GPUI has its own repository** (Top pick; repo_library; email) - GPUI, the Rust UI framework behind Zed, now has its own Apache 2.0 repo with agent-facing AGENTS.md and skills, which matters if you build agent-assisted native UIs.
  - Link: https://zed.dev/blog/gpui-own-repository?utm_source=tldrnewsletter

- **Universal Brain Model** (Top pick; model_release; email) - Meta's open-released brain-activity prediction model and benchmarks are research-only, with no direct tooling or API change for your Claude, Salesforce, or frontend stack.
  - Link: https://aidemos.atmeta.com/universal-brain/blog/?utm_source=tldrnewsletter

- **GPT-6.3 Astra: First Impressions with Anton Biryukov at Ramp** (Top pick; model_release; youtube) - A new OpenAI model (GPT-6.3 Astra) reportedly produced a video walkthrough unprompted when asked to explain a game, which is a notable multimodal output change worth testing against your Claude/OpenA…
  - Link: https://www.youtube.com/watch?v=w8gtRpm40QA

- **A NEW GITHUB LIST CATALOGS 89 FREE AI API PROVIDERS AND 458 FREE MODEL ROUTES, 82 OF THEM WITH NO C…** (Top pick; repo_library; x) - Lists 89 free AI API providers and 458 model routes (82 with no credit card required), plus a rate-limit failover router, useful for cheap prototyping and fallback routing.
  - Link: https://x.com/RoundtableSpace/status/2131958539417518199

- **hejingzhouai/geminidock** (Top pick; agents_mcp_skills; github) - It exposes the local macOS Gemini.app as a background MCP subagent callable from Claude Code, Cursor, and Codex, which is relevant if you want a second model in your agent workflow without new API ke…
  - Link: https://github.com/hejingzhouai/geminidock

- **Anneal** (Top pick; repo_library; email) - Google's alpha Rust formal verifier checks programs against specs and proofs in Lean 4, useful for agent-written code you need to trust, though still early.
  - Link: https://github.com/google/anneal?utm_source=tldrdev

- **Scaling Git to 40 million repos** (Top pick; dev_tooling; email) - Cloudflare's Artifacts shows how a Git backend built on per-repo Durable Objects with embedded SQLite scales, useful if you're weighing agent-facing repo storage or Workers-based infrastructure.
  - Link: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos?utm_source=tldrdev

- **How to get the most out of Claude Duet** (Notable; agents_mcp_skills; youtube) - Claude Duet, a proactive work agent, has left research preview and is now on iOS, Android, Mac, and web, though not yet in the EEA, UK, or Switzerland.
  - Link: https://www.youtube.com/watch?v=GdhaI9s6Unc

- **Tinker Serving public beta** (Notable; dev_tooling; email) - Tinker Serving's public beta lets you host several open models, including Qwen and DeepSeek variants, behind an API, which could replace self-hosting for agent backends.
  - Link: https://thinkingmachines.ai/news/tinker-serving/?utm_source=tldrai

- **Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory** (Notable; agents_mcp_skills; youtube) - Factory's Workstreams talk details persistent agent goals, shared memory, and sandboxed orchestration with checkpoints relaxed as reliability is measured, a concrete pattern for running agent teams i…
  - Link: https://www.youtube.com/watch?v=PEkRWqhBbl4

- **CSS Wrapped 2026** (Notable; dev_tooling; email) - Chrome's roundup covers 33 CSS and web platform features shipped in 2026, useful for spotting new styling capabilities to adopt in React/Tailwind projects.
  - Link: https://developer.chrome.com/blog/css-wrapped-2026?utm_source=tldrdev

- **Brain Perception Decoder** (Notable; research; email) - This is a neuroscience research demo, with no coding tools, APIs, or agent infrastructure for you to adopt, so it has little direct relevance to your stack.
  - Link: https://aidemos.atmeta.com/brain-perception-decoder?utm_source=tldrnewsletter

- **Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer** (Notable; agents_mcp_skills; youtube) - Practical workflow advice for reducing review burden from coding agents, including cleanup prompts, evidence-backed code review, and planning with decisions first, all directly applicable to a Claude…
  - Link: https://www.youtube.com/watch?v=-ZQHi-OiED0

- **Qwen-SVG** (Notable; repo_library; email) - Qwen-SVG represents multimodal output as editable, executable code rather than opaque pixels, which could matter for anyone building generated-asset pipelines in code.
  - Link: https://github.com/QwenLM/Qwen-SVG?utm_source=tldrai

- **What It Takes to Run a Company on Agent Swarms — Karan Vaidya, Composio** (Notable; agents_mcp_skills; youtube) - Shows a production pattern for agent swarms covering triggers, scoped app access, and prompt-injection defenses, relevant to anyone building agent infrastructure.
  - Link: https://www.youtube.com/watch?v=UexsaUJzmjg

## 2026-12-12

- **Claude Code 2.1.341 – 2.1.346** (AI/Claude tooling) - Run of releases Dec 9–11 tightening sandboxing and observability.
  - Why it matters: sandboxed commands no longer read saved SSH/cloud logins by default (`sandbox.filesystem.allowRead` to opt in); new `sandbox.allowNewRepositories` (macOS); `customHeadersHelper` for gateways needing short-lived tokens; OpenTelemetry spans now carry `error.type` and failed turns get error status (check alerts); `claude -p` needs `--allow-account-switch` to resume another account's session. Breaking: invalid managed `sandbox` settings now restrict commands or stop startup; Linux sandbox prefers system `bwrap`/`socat`.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.345: workflow resume and model auto-fallback** (AI/Claude tooling) - `p` in `/workflows` resumes failed/stopped workflows without rerunning finished agents; requests flagged as cryptanalysis auto-switch Fable 5.2→5.1 and Opus 5.5→Opus 5; `/release-notes` renamed `/changelog`.
  - Why it matters: cheaper recovery for long multi-agent runs; be aware of silent model switches in automation.
  - Link: https://code.claude.com/docs/en/changelog

- **nanolize (NVlabs)** (GitHub repo) - Agent plugin (Claude Code, Codex, Gemini) that rewrites a repository into a "nano" version with roughly half the code/tokens while preserving selected behaviors; also exposes an MCP server (`nanolize serve`).
  - Why it matters: shrinking a codebase to fit agent context windows and cut token cost; runs on separate branches in `nanolize-runs/`. Benchmarks (e.g. llama.cpp −94.8% tokens) are self-reported.
  - Link: https://github.com/NVlabs/nanolize
  - Safety note: Apache-2.0, owned by NVlabs (NVIDIA), pushed 2026-12-11, ~989 stars, 62 commits. Installs from a GitHub URL via uv/pipx/pip and can run agents unattended; review before installing and avoid `unattended=on` on important checkouts. Created within the last two weeks; couldn't inspect the source in this run.

- **Open Factory Spec (Warp)** (GitHub repo) - v0.1 open, declarative spec for "software factories as code": agents, stages, triggers, runners, human gates, and LLM-judge scorers defined in `factory.yaml` plus Markdown/YAML files.
  - Why it matters: a vendor-neutral way to version and port agent workflows and evals across runtimes; Warp Factories implements it.
  - Link: https://github.com/warpdotdev/open-factory-spec
  - Safety note: MIT, org-owned (warpdotdev), pushed 2026-12-11, ~910 stars. Only 2 commits and early-stage (v0.1); a spec/docs repo with no code to execute.

## 2026-12-12 (AKD)

- **Release notes: claude-code, servers** (Top pick; agents_mcp_skills; github) - Claude Code v2.1.346 adds a macOS sandbox option letting commands clone repos and changes OpenTelemetry spans (failed turns now carry error status), so check dashboards and alerts that count failures…
  - Claude Code: `sandbox.allowNewRepositories` (macOS) lets sandboxed commands clone or create git repos in the project
  - Claude Code: `OTEL_LOG_SYSTEM_PROMPTS` adds system prompts to OpenTelemetry spans; off by default
  - Claude Code: failed turns now set an error status on spans, so check dashboards and alerts that count errors
  - Claude Code: plugin uninstall warns when saved options or secrets may not have been deleted
  - MCP servers v2.8.0: fixes one security vulnerability in `mcp-server…` (notes truncated; check the release page for details)
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346) (github)
  - Also covered by: [modelcontextprotocol/servers v2.8.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0) (github)

- **Google Just Solved AI Coding's Self-Review Problem?** (Top pick; agents_mcp_skills; youtube) - Google's open-source Elephant-Goldfish plugin runs design review in a fresh, memoryless agent session, and works with Claude Code, Codex, and Antigravity.
  - Link: https://www.youtube.com/watch?v=DaKNvTaKo6U

- **Gemini Transcribe 1 and Transcribe Live 1** (Top pick; model_release; email) - Google's new Transcribe Live 1 offers low-latency streaming speech-to-text for voice agents, a possible drop-in for building real-time voice features in the reader's agent stack.
  - Link: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/?utm_source=tldrai
  - Also covered by: [Google just dropped two new Gemini transcription models. >⁠Gemini Transcribe Live 1 handles live au…](https://x.com/RoundtableSpace/status/2131379039827001755) (x)

- **Midjourney V9 adds live previews and thinking mode** (Top pick; model_release; email) - Midjourney V9 adds live prompt previews, a thinking mode, and a 4K upscaler, which matters only if you generate images for your site or side projects and want to test the new models.
  - Link: https://x.com/midjourney/status/2130759354194518145?utm_source=tldrai

- **The Open Data Behind Nemotron Models** (Top pick; model_release; email) - Nvidia released 72 open training datasets behind its Nemotron 3 and 3.5 models on Hugging Face, useful if you want to inspect or reproduce open model training data.
  - Link: https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models?utm_source=tldrai

- **Perplexity adds browser to Agent API** (Top pick; agents_mcp_skills; email) - Perplexity's Agent API now offers a sandboxed Chromium browser tool for form submissions and page actions, a possible alternative to building your own browser-agent setup.
  - Link: https://www.perplexity.ai/hub/blog/introducing-the-browser-in-the-agent-api?utm_source=tldrai

- **Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning** (Top pick; research; web) - Shows evolution strategies can fine-tune LLMs at scale as an alternative to RL, relevant to anyone tracking model training methods, though it's research rather than an adoptable tool.
  - Link: https://arxiv.org/abs/2509.24372

- **Alibaba just launched HappyWan, a video model that generates 45s clips in a single pass. It takes u…** (Top pick; model_release; x) - Alibaba's HappyWan generates 45-second single-pass video with up to 70 reference inputs, relevant to your ComfyUI and Remotion video tooling, though it's a social post with unverified claims.
  - Link: https://x.com/RoundtableSpace/status/2131392308637741478

- **[AINews] GPT-6.3 Astra: OpenAI's 11th Birthday gift is smarter, 3x cheaper cost per task, native audio/video, incredible at 3D rendering, persistent mode** (Top pick; model_release; web) - OpenAI's GPT-6.3 Astra adds a 24-hour persistent reasoning mode and native audio/video input, with roughly 3x cheaper cost per task, which matters for agent workloads if the API pricing and persisten…
  - Link: https://latent.space/p/ainews-template-substack-style-c0d3c3f9f64c1b07/
  - Also covered by: [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) (web)
  - Also covered by: [Introducing GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra) (web)

- **[AINews] TRACE Act tracks Open Weights Downloads** (Top pick; industry_business; web) - This TRACE Act draft would require government ID and identity-linked download records for covered open-weight models, and its parameter and quantization rules could reach quantized derivatives, which…
  - Link: https://latent.space/p/ainews-template-substack-style-02ee96225573512b/

- **Magnitude is an open-source framework that uses visual AI agents to interact with websites and auto…** (Top pick; agents_mcp_skills; x) - Magnitude is an open-source visual browser-automation agent installable via npm, relevant to your agent-infrastructure interests and adoptable within a day, though this post is a secondhand summary a…
  - Link: https://x.com/RoundtableSpace/status/2131452707206738348

- **Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro** (Top pick; agents_mcp_skills; youtube) - This talk covers how to supervise multiple concurrent coding agents with memory, pipelines, and review gates, which is directly relevant to adopting agentic coding workflows in Claude Code or similar…
  - Link: https://www.youtube.com/watch?v=dhlpFrzDyoU

- **These are the 10 hottest GitHub repos this week (save this): 1. Orca https://t.co/161vd39pnM +18.6K…** (Top pick; repo_library; x) - Trending roundup of GitHub repos, several of them relevant to the reader's agent tooling interests: Orca runs Claude Code and Codex fleets, and Skills and ECC target coding-agent harnesses directly.
  - Link: https://x.com/RoundtableSpace/status/2131475356213289073

- **51bodila/all-uncensored-ai** (Top pick; repo_library; github) - A GitHub repo (about 5k stars) that auto-selects and installs an uncensored local model in Ollama, which is mildly relevant to the reader's local-model and agent-infrastructure interests but offers n…
  - Link: https://github.com/51bodila/all-uncensored-ai

- **The state of AI usage in 2026** (Notable; industry_business; email) - Coding agents now drive most token volume and 88% of input tokens are cache reads, so prompt caching design directly affects your cost and latency.
  - Link: https://llmgateway.io/blog/state-of-ai-usage-2026?utm_source=tldrai

- **Does your Next.js app really 'use cache'?** (Notable; dev_tooling; email) - Next.js `use cache` can serve cached page shells while the server still hits the database, so audit your `use cache: remote` usage and any Vercel-cached routes that touch data.
  - Link: https://blog.sentry.io/nextjs-use-cache/?utm_source=tldrdev

- **Building the tldraw MCP server around the browser** (Notable; agents_mcp_skills; email) - For anyone building MCP servers that drive a live UI, tldraw's shift to controlling the user's open browser tab (not a cloud browser) is a concrete architecture pattern worth studying.
  - Link: https://tldraw.dev/blog/building-the-tldraw-mcp-changed-how-we-think-about-the-browser?utm_source=tldrdev

- **Pretraining Data Can Play Large Role in Misalignment** (Notable; research; email) - Anthropic's finding that pretraining data can instill misalignment that standard post-training doesn't reliably remove matters for anyone building agents that rely on Claude's behavioral guarantees.
  - Link: https://alignment.anthropic.com/2026/pretraining-misalignment/?utm_source=tldrai

## 2026-12-11

- **Async tools** (AI/Claude tooling) - Claude can keep working on other parts of a task while a tool call (build, test run, big search) is still pending; your app sends the result back later.
  - Why it matters: agent loops that block on 20-minute test suites or long data jobs can overlap that wait with other work. Generally available in the Messages API, public beta in Managed Agents (enable at session creation); requires Opus 4.8 or newer. Existing tool definitions keep working; you choose per call which results to defer.
  - Link: https://claude.com/resources/articles/async-tools

- **Claude Code v2.1.340 / v2.1.341 security and headless changes** (AI/Claude tooling) - Dec 8-9 releases tighten defaults that affect scripted and scheduled runs.
  - Why it matters: accept-edits mode now asks before every `mv` (headless/scheduled runs need an allow rule like `Bash(mv *)`); sandboxed commands no longer read saved SSH/cloud logins unless `sandbox.filesystem.allowRead` is set; `claude -p` refuses to resume another account's session without `--allow-account-switch`; new `customHeadersHelper` setting for gateways needing short-lived tokens; `lockedEffortLevel` managed setting; faster `/compact`.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Tag generally available in Slack** (AI/Claude tooling) - Mention Claude like a teammate, or set it to monitor a channel and handle triage and investigation.
  - Why it matters: a ready-made surface for incident/bug triage without building your own Slack bot.
  - Link: https://claude.com/resources/articles/claude-tag-generally-available-in-slack

- **nanolize (NVlabs)** (GitHub repo) - Tool that "nanolizes" a repository into a smaller one with half the code while preserving selected behaviors.
  - Why it matters: an interesting approach to shrinking codebases or building minimal reproductions; worth trying on a small project before trusting it on real code.
  - Link: https://github.com/NVlabs/nanolize
  - Safety note: Apache-2.0; published by NVIDIA's research org (NVlabs); pushed 2026-12-11; ~934 stars per GitHub search metadata. Repo was created within the last ~week and I could not inspect its code or contributor list this run (repo API access was blocked), so review before running.

## 2026-12-11 (AKD)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; dev_tooling; github) - Claude Code v2.1.345 adds workflow resume and model auto-switching for flagged messages, and the Python SDK v2.20.0 adds Project tag filtering to usage reports, so check both if you run agents or tra…
  - Claude Code: press `p` in `/workflows` to resume failed or stopped workflows without rerunning finished agents
  - Claude Code: Shift-click selects text in fullscreen mode, in terminals that pass Shift-clicks through
  - Claude Code: `/login` now supports Vertex AI Workforce Identity and Microsoft Entra ID for Enterprise-managed orgs
  - Claude Code: cryptanalysis-flagged messages auto-switch to a fallback model; fast mode draws from usage credits
  - Anthropic Python SDK 2.20.0: Project tag filtering and grouping added to usage and cost reports and the Admin API
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.345](https://github.com/anthropics/claude-code/releases/tag/v2.1.345) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.20.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.20.0) (github)

- **Google launches Gemini Agent for Workspace with Anthropic and OpenAI support and 'Minis'** (Top pick; agents_mcp_skills; email) - Google's Gemini Agent now runs inside Workspace apps and can route work to Claude and OpenAI models from one admin console, which matters if you build agents against multiple model APIs.
  - Link: https://venturebeat.com/orchestration/google-launches-its-gemini-agent-for-workspace-with-support-for-anthropic-openai-and-new-minis-for-individual-employees?utm_source=tldrnewsletter
  - Also covered by: [Bringing the Gemini agent to businesses everywhere](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/?utm_source=tldrai) (email)

- **React Native 0.89** (Top pick; dev_tooling; email) - React Native 0.89 makes Swift Package Manager the default for new iOS projects and enables the Shared Animation Backend by default, which matters only if you touch mobile or RN code, since your stack…
  - Link: https://reactnative.dev/blog/2026/12/09/react-native-0.89?utm_source=tldrdev

- **MiniMax Code** (Top pick; agents_mcp_skills; email) - An open-source terminal coding agent with TypeScript and Python SDKs, claiming Claude Code-level quality at 57% fewer tokens; worth benchmarking against your Claude Code workflow.
  - Link: https://github.com/MiniMax-AI/minimax-code#technical-report?utm_source=tldrai

- **FLUX 3.1 Video** (Top pick; model_release; email) - A new open video model that takes images, clips, and audio together and outputs video with sound, relevant to your ComfyUI and Remotion/HyperFrames pipeline.
  - Link: https://bfl.ai/blog/flux-3-1-video?utm_source=tldrai

- **Claude Duet: Work has a new rhythm** (Top pick; agents_mcp_skills; youtube) - Claude Duet is now generally available as a proactive work agent with email and calendar access, a possible new surface to evaluate against your own agent and MCP workflows.
  - Link: https://www.youtube.com/watch?v=EGV79NQS7O0

- **FLUNG 8B: Black Forest Labs' First Language Model, Tested Locally** (Top pick; model_release; youtube) - Black Forest Labs' first language model (FLUNG 8B) is runnable locally, which matters if you want an open-weight model for local agent or image-prompting experiments; it is a tutorial, so benchmarks…
  - Link: https://www.youtube.com/watch?v=6m6CbYimP-I

- **Anthropic announces Explore, a Claude artifacts app store** (Top pick; dev_tooling; web) - Anthropic's Explore is a new marketplace for Claude artifacts, relevant to anyone building or distributing Claude-generated apps and tools.
  - Link: https://claude.com/resources/articles/explore-artifacts
  - Also covered by: [Anthropic launches Explore for sharing Claude creations](https://9to5mac.com/2026/12/09/anthropic-launches-explore-for-sharing-claude-tools-at-work/?utm_source=tldrai) (email)

- **Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double** (Top pick; research; web) - Compares Gemini, Jev, and Clef as security decision models for gating agent tool calls, with Jev letting nearly half of attacks through at default threshold, relevant to agent-security choices.
  - Link: https://latent.space/p/decision-models-security/

- **We've had questions about how to set up Claude Approvals (in beta on Team and Enterprise plans). Yo…** (Top pick; agents_mcp_skills; x) - Claude Approvals (beta on Team/Enterprise) lets a policy file govern which PRs Claude can approve, with an observe mode to test decisions before enforcing, a directly adoptable agent-workflow control.
  - Link: https://x.com/ClaudeDevs/status/2131114528100237504

- **If you're trying Claude Duet today, it also works with Claude Code! It can start new sessions and m…** (Top pick; dev_tooling; x) - Claude Duet can now start and message running Claude Code sessions, cloud or local via Remote Control, which is a new multi-agent workflow to test.
  - Link: https://x.com/ClaudeDevs/status/2131092474659541373

- **one claude skill turns any messy folder into a setup a single agent can run on its own numbered fol…** (Top pick; agents_mcp_skills; x) - A free MIT-licensed Claude skill that restructures a messy folder into numbered folders and markdown state so one agent can run the workflow, with no multi-agent framework needed.
  - Link: https://x.com/RoundtableSpace/status/2131279061939110097

- **SpaceZephyr/awesome-design-for-agents** (Top pick; repo_library; github) - A curated list of UI and motion design references plus 50 open-source design agent skills for Claude Code, Codex, and Cursor, useful as a ready-made skill source for frontend work.
  - Link: https://github.com/SpaceZephyr/awesome-design-for-agents

- **7 github repos to turn claude code into a full multi-agent setup: 1.⁠ ⁠claude code: the engine itse…** (Top pick; agents_mcp_skills; x) - Curated list of Claude Code multi-agent repos, including the orchestrator/subagent cookbook and a ready-made subagent library usable via .claude/agents; mostly a reading list rather than news.
  - Link: https://x.com/RoundtableSpace/status/2131022370551083502

- **Imagine having an entire team of AI developers working inside Claude Code Ruflo is an open-source o…** (Top pick; agents_mcp_skills; x) - Ruflo is an open-source multi-agent orchestrator for Claude Code installable via npm, relevant to agentic coding workflows, though the post itself offers no benchmarks or security details.
  - Link: https://x.com/RoundtableSpace/status/2131173366619144443

- **you can now build a roblox game by just talking to claude code 1. roblox's own mcp server https://t…** (Top pick; agents_mcp_skills; x) - Roblox now offers its own MCP server plus several third-party bridges, so Claude Code can drive Roblox Studio directly, which is a concrete, adoptable path for an agentic-coding workflow.
  - Link: https://x.com/RoundtableSpace/status/2131263962922529224

- **NavyAccountant/AI-SDK-TypeScript-Toolkit** (Top pick; repo_library; github) - A provider-agnostic TypeScript toolkit for building AI apps and agents, relevant to the reader's TypeScript stack, though it's a small (116-star) project to vet before adopting.
  - Link: https://github.com/NavyAccountant/AI-SDK-TypeScript-Toolkit

- **warpdotdev/open-factory-spec** (Top pick; repo_library; github) - A community spec for declaring software factories (agent-driven build pipelines) that could standardize how you structure agentic coding workflows, though it's an early 288-star project to evaluate b…
  - Link: https://github.com/warpdotdev/open-factory-spec

- **someone ran qwen4 35b on a 12gb rtx 3060 and it's almost 2x faster on strata than llama.cpp ~125 to…** (Top pick; dev_tooling; x) - Claims a Qwen 35B model runs about 2x faster on a 12GB RTX 3060 via "strata" versus llama.cpp, but this is an unverified single-source X post with no linked benchmark.
  - Link: https://x.com/RoundtableSpace/status/2130992172174389642

- **Anthropic is reportedly testing an Auto model router for Claude Enterprise, now in private beta. > …** (Top pick; model_release; x) - If confirmed, Claude Enterprise's Auto router would pick Opus, Sonnet, or Haiku per chat, which could change model behavior and cost for API and Claude Code users who pin models.
  - Link: https://x.com/RoundtableSpace/status/2131135618444931243

- **Ideogram 4.6 Dev** (Notable; model_release; email) - Open-weight image editing model that changes only described regions, runnable locally, so it could slot into your ComfyUI pipeline for targeted edits.
  - Link: https://ideogram.ai/models/4.6-dev?utm_source=tldrai

- **Cloudflare open-sources its security-audit skill** (Notable; agents_mcp_skills; email) - Cloudflare's open-sourced security-audit skill is directly adoptable for an agentic coding workflow, with a concrete cost estimate ($15-$100 per audit) and a reusable skill format for Claude Code.
  - Link: https://blog.cloudflare.com/new-security-audit-skill?utm_source=tldrnewsletter

- **The State of Production AI in 2026** (Notable; industry_business; email) - Open-weight models now carry 62% of Vercel AI Gateway tokens, up from 7% in 11 months, and agents drive most spend, which matters for your model-choice and cost decisions in agent builds.
  - Link: https://vercel.com/blog/the-state-of-production-ai-in-2026?utm_source=tldrdev

- **Qwen4 35B A3B vs Gemini 4 Neon: Open-Weights vs Mid-Tier Closed** (Notable; research; youtube) - A side-by-side test of open-weight Qwen4 35B A3B against Gemini 4 Neon on bug fixing, vision, and reasoning, useful for deciding whether a self-hostable model can replace a closed API for coding task…
  - Link: https://www.youtube.com/watch?v=QhYVcyfyQCY

- **Claude Code Review, explained** (Notable; dev_tooling; youtube) - Anthropic's Code Review team explains how they tuned an agent's review criteria and trustworthiness, with lessons applicable to building your own review pipeline on Claude Code.
  - Link: https://www.youtube.com/watch?v=ghg9q7ptPtg

- **recall-eval: Can an Agent's Memory Find the Answer?** (Notable; research; email) - A new benchmark (676 questions, scorer, baseline) for whether agent memory tools actually retrieve answers from real coding sessions, useful for evaluating memory setups in your agent workflows.
  - Link: https://huggingface.co/blog/recall-eval?utm_source=tldrai

- **What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa** (Notable; research; youtube) - For an agent builder, this covers why agents need a live search layer beyond model memory, plus a concrete retrieval benchmark (ATLAS) and cited-excerpt extraction to adopt.
  - Link: https://www.youtube.com/watch?v=4P4T9fvAsmA

- **Kandinsky ImageSR 2.0 Tested Locally: Can It Really Restore Fine Detail?** (Notable; model_release; youtube) - A local image super-resolution model distributed as a Diffusers bundle, relevant if you do AI image tooling in ComfyUI-style pipelines, though this is a how-to test rather than an API or workflow cha…
  - Link: https://www.youtube.com/watch?v=VVge2O64ghA

## 2026-12-10

- **Claude Code v2.1.339 and v2.1.340** (AI/Claude tooling) - Two releases from the last few days. v2.1.339 puts Haiku 5.5 in `/model` on Bedrock, Vertex and Foundry. v2.1.340 adds a `lockedEffortLevel` managed setting and Google sign-in in `/login` for Vertex AI orgs.
  - Why it matters: Teams on cloud-provider endpoints can use Haiku 5.5 for cheap subagent work. Admins can pin effort levels for cost control. v2.1.340 also makes auto mode block browser and simulator actions from MCP servers when its safety check flags them, and accept-edits mode now asks before every `mv`.
  - Link: https://github.com/anthropics/claude-code/releases

- **Admin API: organization IP allowlist (beta)** (AI/Claude tooling) - You can now read and replace your organization's IP allowlist programmatically through the Anthropic Admin API.
  - Why it matters: Network access policy can be managed as code, for example in Terraform or CI. The same Dec 9 notes add Compliance Access Keys (`read:compliance_org_data`) for reading connectors and connector requests in Claude Enterprise, which helps audit which MCP connectors are in use.
  - Link: https://platform.claude.com/docs/en/release-notes/api

_No GitHub repos were added today. I couldn't verify a repo against a primary source this run, because the GitHub API was unavailable and the trending sites weren't reachable._

## 2026-12-10 (AKD)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; dev_tooling; github) - Claude Code v2.1.341 adds a `customHeadersHelper` setting for gateway auth and fixes auto-mode startup, while anthropic-sdk-python v2.19.0 adds async tools and Managed Agents permission policies, so…
  - Claude Code v2.1.341 adds `customHeadersHelper`, a setting for a command that injects HTTP headers into model requests, e.g. short-lived gateway tokens.
  - Claude Code v2.1.341 fixes sessions starting in auto mode when a top-level `defaultMode: "default"` is set in managed or user settings.
  - Claude Code v2.1.341 fixes remote MCP servers re-prompting sign-in across concurrent sessions, and dropped answers to server questions.
  - Anthropic Python SDK v2.19.0 adds async tools (`wait_20261101`, `capabilities.async_tools`) and `status` on tool results for Managed Agents.
  - Anthropic Python SDK v2.19.0 adds `permission_policy` on Managed Agents custom tools, relevant to agent security controls.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.341](https://github.com/anthropics/claude-code/releases/tag/v2.1.341) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.19.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.19.0) (github)

- **Cloudflare CLI (cf) 1.0 is generally available** (Top pick; dev_tooling; email) - Cloudflare's cf CLI 1.0 is now the recommended default, with JSON output and --dry-run aimed at coding agents, and it can replace wrangler.jsonc with typed cloudflare.config.ts, so existing Wrangler…
  - Link: https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/?utm_source=tldrdev

- **We're launching async tools on the Messages API and Claude Managed Agents. Claude can now keep work…** (Top pick; dev_tooling; x) - Anthropic's Messages API and Managed Agents now support async tools, so Claude can keep working while long-running tool calls like test suites or data jobs finish.
  - Link: https://x.com/ClaudeDevs/status/2130763921577726006

- **Auto mode in Claude Managed Agents reviews built-in and MCP tool calls before they run, so you don'…** (Top pick; agents_mcp_skills; x) - Auto mode now reviews custom tool calls too, and your app reads an `evaluated_permission` field to decide whether to execute, which matters if you build on Managed Agents with MCP or custom tools.
  - Link: https://x.com/ClaudeDevs/status/2130819221160431840

- **Workload Authorization Grant** (Top pick; agents_mcp_skills; email) - An open OAuth-based standard for agent credentials, co-authored by Anthropic and OpenAI and in beta in Claude Managed Agents, relevant to agent security and auth design.
  - Link: https://claude.com/resources/articles/workload-authorization-grant?utm_source=tldrai

- **Shopify rewrites Storefront Renderer in Rust in 90 days** (Top pick; industry_business; email) - It shows a concrete agent-driven rewrite workflow: a fleet of AI agents checked against shared saved request/response specs, a reusable pattern for your own migrations.
  - Link: https://shopify.engineering/rust?utm_source=tldrdev

- **Google just open sourced the skills behind its Gemini demos. Demolab ships a deep-research skill an…** (Top pick; agents_mcp_skills; x) - Google's open-sourced Demolab skills (deep-research, frontend-design) install directly into Claude Code, so they're a quick, adoptable addition to test.
  - Link: https://x.com/RoundtableSpace/status/2130818527028473949

- **[AINews] Nano Banana 3: Editability is All You Need** (Top pick; model_release; web) - Google's Nano Banana 3 adds layer-based, editable image output (including SVG) through a chat interface, which matters if you build image tooling on the Gemini API since editing workflows may change.
  - Link: https://latent.space/p/ainews-nano-banana-3-editability-is-all-you-need/
  - Also covered by: [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/?utm_source=tldrai) (email)
  - Also covered by: [Google unveils Nano Banana 3 image model supporting transparency and layers](https://arstechnica.com/ai/2026/12/google-unveils-nano-banana-3-image-model-supporting-transparency-and-layers/?utm_source=tldrnewsletter) (email)

- **AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind** (Top pick; model_release; youtube) - Relevant for an agent builder: it covers voice as a front end for delegating work to remote managed agents, plus the native-audio versus cascaded-pipeline tradeoffs on latency and control, though it…
  - Link: https://www.youtube.com/watch?v=G1vNAkHrKIQ

- **Our PRs doubled every 45 days. Here's how code review kept up** (Top pick; agents_mcp_skills; email) - This describes a concrete code-review workflow (risk-tiered routing with fewer human approvals) that a Claude Code user could evaluate and adapt for their own team's PR process, with measured revert-…
  - Link: https://claude.dev/blog/our-prs-doubled-every-45-days/?utm_source=tldrdev
  - Also covered by: [From June to October we merged 7x as many changes across Claude Code and our apps, while our revert…](https://x.com/ClaudeDevs/status/2130803209757458886) (x)

- **Introducing Explore** (Top pick; dev_tooling; youtube) - A new beta "Explore" page in Claude lets you browse, remix, and adapt others' artifacts, and Team/Enterprise orgs get a shared internal version.
  - Link: https://www.youtube.com/watch?v=fUFePz0A2bs

- **Neural networks learn from text, images and code. Theta learns from other neural networks. Weight S…** (Top pick; model_release; x) - Theta is an MIT-licensed model that encodes and decodes neural network weights, with self-reported ImageNet results (60–67% vs 76% original) that are unverified and not yet run by the author.
  - Link: https://x.com/RoundtableSpace/status/2130463689367339294

- **We're expanding agent governance in self-hosted Claude Managed Agents with risk detection. You can …** (Top pick; agents_mcp_skills; x) - Self-hosted Claude Managed Agents now get daily session review that flags risky behavior like credential misuse or data exfiltration, relevant to anyone deploying agents with vaulted credentials.
  - Link: https://x.com/ClaudeDevs/status/2130723893526552608

- **Studying is about to become a side quest. Game-Anything is an open-source harness from HKU's data l…** (Top pick; repo_library; x) - Game-Anything is an MIT-licensed harness that turns a topic into a playable browser game via Claude Code or Codex, a quick, adoptable tool for an agentic-coding workflow, though it's mostly an educat…
  - Link: https://x.com/RoundtableSpace/status/2130810977763360931

- **Anthropic tries to block Claude from being used to crack security systems** (Top pick; agents_mcp_skills; web) - Anthropic is adding restrictions on using Claude to attack security systems, which may affect how security-testing and pentesting work is done with Claude-based tools.
  - Link: https://www.bbc.com/news/articles/cmg46px4gee7o

- **google open sourced anneal, a tool that formally proves your rust code is correct pair it with AI c…** (Top pick; repo_library; x) - Google open-sourced Anneal, a formal verifier for Rust that AI coding agents can't pass without genuinely correct code, useful for agent-written Rust workflows.
  - Link: https://x.com/RoundtableSpace/status/2130599585391182198

- **browser-use/ui-harness** (Top pick; agents_mcp_skills; github) - Exposes Chrome and native macOS apps to agents over MCP, so it's directly relevant to agent sandboxing and security concerns, since it grants broad local control.
  - Link: https://github.com/browser-use/ui-harness

- **Someone built a Claude Code plugin that opens a local 3D studio when you type /3d. → Give it pictur…** (Top pick; agents_mcp_skills; x) - A Claude Code plugin (/3d) that generates textured, rigged, animated 3D models locally and exports GLB/FBX/USDZ, relevant to agentic tooling and AI asset pipelines, though its MIT license doesn't cov…
  - Link: https://x.com/RoundtableSpace/status/2130841177121345726

- **PatrolNinjaVelocity/AI-SDK-App-Toolkit** (Top pick; repo_library; github) - A TypeScript toolkit for building provider-agnostic AI apps and agents, relevant to the reader's React/TypeScript stack, though its 116 stars and thin description suggest vetting before adopting.
  - Link: https://github.com/PatrolNinjaVelocity/AI-SDK-App-Toolkit

- **In our new Alignment Science blog post, we present several lines of evidence that pretraining data …** (Top pick; research; x) - Anthropic's Alignment Science post argues pretraining data can drive misalignment and recommends filtering high-risk data, which matters if you build or fine-tune models.
  - Link: https://x.com/AnthropicAI/status/2130790798488994004

- **AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind** (Notable; agents_mcp_skills; youtube) - This matters because it shows how to give a remote coding agent credentials and MCP access while keeping secrets outside the sandbox, via the Gemini Credentials API and egress proxy.
  - Link: https://www.youtube.com/watch?v=8y9S9nh60zQ

- **AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind** (Notable; agents_mcp_skills; youtube) - This talk shows how to turn repeated context-pasting into reusable agent skills, CLIs, and recurring retrospectives, a practical workflow you could start adopting this week in Claude Code.
  - Link: https://www.youtube.com/watch?v=GURwzKssTnk

- **Open Artifacts** (Notable; repo_library; email) - An open, agent-agnostic way for coding agents to output editable local slides, UI designs, spreadsheets, and dashboards is relevant to your Claude Code and MCP workflow.
  - Link: https://github.com/openartifactsai/open-artifacts?utm_source=tldrdev

- **Muse Ember 1.1** (Notable; model_release; email) - Meta's Muse Ember 1.1 scores 41 on the Artificial Analysis index, ahead of Claude Haiku 5.5, which matters if you're weighing small models for agent or coding workloads.
  - Link: https://research.meta.ai/blog/muse-ember-1-1?utm_source=tldrai

- **Hermes Agent** (Notable; agents_mcp_skills; email) - Open-source agent runtime with persistent memory and reusable skills, which overlaps with Claude Agent SDK and skills patterns you already build on, so worth comparing its design and sandboxing.
  - Link: https://github.com/NousResearch/hermes-agent?utm_source=tldrai

- **Domyn Agents + Qwen4-35B-A3B: Build Fast, Stay in Control** (Notable; agents_mcp_skills; youtube) - Domyn Agents turns a local or hosted model into a computer-working assistant with hooks for blocking commands, relevant to agent sandboxing and safety in your stack.
  - Link: https://www.youtube.com/watch?v=XnfuZLZcfWQ

- **Nanbeige4.3-3B: A Looped 3B Model Tested Locally** (Notable; model_release; youtube) - A compact 3B agentic model with a looped architecture, tested locally with vLLM, relevant if you want small local models for coding or agent subtasks.
  - Link: https://www.youtube.com/watch?v=XDrT-67gSY8

- **MayorBurst81/TanStack-AI-Toolkit** (Notable; repo_library; github) - A TypeScript toolkit for streaming chat, typed tools, and multi-provider agents, relevant to your React/TypeScript stack, though it's a low-star repo so verify maintenance before adopting.
  - Link: https://github.com/MayorBurst81/TanStack-AI-Toolkit

- **Manevoappraise/TanStack-AI-SDK** (Notable; repo_library; github) - A provider-agnostic, type-safe TypeScript SDK for streaming chat and agents, useful for the React/Vite/TypeScript stack if you want to avoid locking into one model API.
  - Link: https://github.com/Manevoappraise/TanStack-AI-SDK

- **someone rewrote blender's MCP server in rust claude can now build and edit 3D scenes in blender jus…** (Notable; agents_mcp_skills; x) - A community Rust rewrite of Blender's MCP server exposes 26 tools for Claude to build, texture, animate, and render 3D scenes, which is relevant to your MCP and AI image/video tooling work.
  - Link: https://x.com/RoundtableSpace/status/2130607134966727106

## 2026-12-09

- **Claude Code v2.1.339 / v2.1.340** (AI/Claude tooling) - Dec 7-8 releases: Haiku 5.5 in `/model` on Bedrock, Vertex and Foundry; `/background` and `/fork` in Code Mode; Remote Control now asks before enabling by default.
  - Why it matters: scheduled/headless runs need action. Accept-edits mode now prompts before every `mv` (add an allow rule such as `Bash(mv *)`), and self-hosted runners using `--trust-workspace false` must move allow rules and settings into the host's `settings.json` (breaking change in 2.1.339). Worktree removal no longer discards unsaved work.
  - Link: https://github.com/anthropics/claude-code/releases

- **Claude Code v2.1.337** (AI/Claude tooling) - `/plugin install <git address>` installs plugins straight from a git, HTTPS or `owner/repo` address; skills can be run in the background in Desktop, cloud and Remote Control sessions.
  - Why it matters: easier sharing of internal plugins/skills across a team without a marketplace; lower memory use in long terminal/VS Code sessions and `claude -p`.
  - Link: https://github.com/anthropics/claude-code/releases

- **chrome-devtools-mcp** (GitHub repo) - Official Chrome DevTools MCP server and CLI that lets coding agents inspect and drive a live Chrome (performance traces, network requests, console, screenshots, Puppeteer-based automation).
  - Why it matters: lets an AI agent verify front-end changes, debug runtime errors and profile pages itself instead of guessing from source.
  - Link: https://github.com/ChromeDevTools/chrome-devtools-mcp
  - Safety note: Apache-2.0, ~62.6k stars, under the ChromeDevTools org; GitHub page showed no commit date and the contributor count was not verified, so last-commit recency was not confirmed. Review MCP permissions as with any browser-control tool.

## 2026-12-09 (AKD)

- **Claude Managed Agents and Claude Tag now support Workload Authorization Grants (WAG) in beta. WAG i…** (Top pick; agents_mcp_skills; x) - Workload Authorization Grants (WAG) is a new open standard, co-authored by Anthropic, for agents to access systems under their own identity, now in beta for Managed Agents and Claude Tag.
  - Link: https://x.com/ClaudeDevs/status/2130359349377986909

- **Cohere Transcribe 2** (Top pick; model_release; email) - Two new Apache 2.0 open-weight speech recognition models (Transcribe 2 and a Nano variant) that Cohere says lead open models on English word error rate, usable for self-hosted voice input in agent wo…
  - Link: https://cohere.com/blog/transcribe-2?utm_source=tldrai

- **Copilot Fusion: #1 among coding agents** (Top pick; model_release; email) - Copilot Fusion claims top coding-agent ranking at about one-third Claude Code/Opus 5.5 cost per task, a direct comparison worth checking against your own agent workloads.
  - Link: https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/?utm_source=tldrai

- **Release notes: claude-code** (Top pick; dev_tooling; github) - Adds admin-level controls to Claude Code (locked effort level, enforced loaded settings, Vertex AI Google sign-in, audit logging) relevant if you deploy it in enterprise or Salesforce-adjacent orgs.
  - Claude Code now supports `lockedEffortLevel` in managed settings, letting admins fix effort level org-wide.
  - `/login` offers Google sign-in for orgs using Vertex AI via the Enterprise Admin Console, replacing gcloud credentials.
  - Gateway adds `managed.require_loaded_settings`, refusing requests from clients that haven't loaded org settings.
  - Gateway audit events now include sign-ins plus each request's IP address and user agent.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.340](https://github.com/anthropics/claude-code/releases/tag/v2.1.340) (github)

- **Meta's Mini-Frontier-Lab** (Top pick; research; email) - Meta's open benchmark tests whether agents can actually run the full LLM training-to-serving pipeline, a useful yardstick for evaluating agentic coding tools on hard, multi-stage infrastructure work.
  - Link: https://github.com/facebookresearch/Mini-Frontier-Lab?utm_source=tldrai

- **Google Just Solved AI's Biggest Memory Problem?** (Top pick; research; youtube) - Google Research's "sleep" method consolidates new knowledge into weights and tests continual learning without forgetting, a research preview with no adoptable API yet.
  - Link: https://www.youtube.com/watch?v=X7_rbPb0Zpg

- **Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel** (Top pick; agents_mcp_skills; youtube) - This matters because it shows a concrete way to build a permissioned, sandboxed agent harness with Vercel's eve, covering approvals, durable workflows and Slack deployment.
  - Link: https://www.youtube.com/watch?v=8ySD9XA19_Y

- **Stream a Vercel Sandbox desktop to your browser or chat client** (Top pick; agents_mcp_skills; email) - Gives agent work a visible, interactive desktop inside a Vercel Sandbox, so you can watch or take over an agent's GUI actions, relevant to agent sandboxing and workflow.
  - Link: https://vercel.com/changelog/stream-a-vercel-sandbox-desktop-to-your-browser-or-chat-client?utm_source=tldrdev

- **Google's Gemini team released a free frontend design skill, and it works in Claude Code In their te…** (Top pick; agents_mcp_skills; x) - Google's Gemini team published a free frontend design skill that installs into Claude Code with one `npx skills add` command, a quick adoption path for your React/Tailwind work.
  - Link: https://x.com/RoundtableSpace/status/2130161699265147162

- **Scaling a coordinated response to critical vulnerabilities** (Top pick; agents_mcp_skills; web) - OpenAI describes using Codex to coordinate vulnerability response and test defenses before patches ship, relevant to agent-driven security workflows for anyone building with coding agents.
  - Link: https://openai.com/index/vulnerability-response-with-ai

- **Most open-source noise filters fall apart when other people are talking in the background. HarmoChr…** (Top pick; repo_library; x) - A CPU-only ONNX voice isolator for LiveKit and Pipecat agents could slot into a voice stack, but the weights are non-commercial and the sub-9 ms latency is self-reported.
  - Link: https://x.com/RoundtableSpace/status/2130448589780320324

- **Luban-Agents/Luban** (Top pick; agents_mcp_skills; github) - Luban is a small, 95-star embodied-agent framework; its closed-loop execution design is only loosely relevant to coding-agent work unless you plan to build robotics or physical-agent integrations.
  - Link: https://github.com/Luban-Agents/Luban

- **How Web Time Travel Helps Post-Train Models in Forecasting** (Top pick; dev_tooling; web) - Relevant to agent builders: point-in-time web search APIs (like Parallel's Lookback) let you build verifiable RL or eval environments where agents answer time-bound questions against archived pages.
  - Link: https://latent.space/p/time-travel/

- **⚡️ The State of Agentic Commerce — Jan Čurn, CEO of Apify** (Top pick; agents_mcp_skills; web) - Apify is paying out about $2M a month to developers selling pay-per-result scrapers, and the piece details how x402 and machine payments let agents pay for tools without a human checkout, relevant to…
  - Link: https://latent.space/p/apify/

- **Our new blog post covers common agent harness anti-patterns that can limit Claude's performance. We…** (Top pick; agents_mcp_skills; x) - Anthropic's official post lists agent harness anti-patterns that hurt Claude's performance, plus a skill to detect and fix them in your own agent setup.
  - Link: https://x.com/ClaudeDevs/status/2130377920824877172

- **Grok Build launches multiplayer agents** (Notable; dev_tooling; email) - Grok Build's Cloud Agents now accept @Build mentions in Slack, GitHub, and Jira so teammates can steer a running agent, relevant to your agentic workflow interests.
  - Link: https://cursor.com/changelog/multiplayer-slack?utm_source=tldrai

- **Nano Banana 3: Precision and Control Over Image: Tested** (Notable; model_release; youtube) - Tests Google's Nano Banana 3 image model on precise editing and layer decomposition, relevant to adopting it in image tooling; the description is mostly promotional for an unrelated inference service.
  - Link: https://www.youtube.com/watch?v=sPbQqihePKU

- **The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databricks** (Notable; agents_mcp_skills; youtube) - Relevant to agent sandboxing and isolation: it covers copy-on-write database branching and branchable sandboxes so parallel agents can test competing fixes before anything reaches production.
  - Link: https://www.youtube.com/watch?v=1KedACPCONk

- **MiniCPM5 15B-A2.5B Locally: On-Device Agents** (Notable; model_release; youtube) - A 15B-parameter open model with 2.5B active parameters, runnable locally for on-device agent work, which fits the reader's interest in local agent infrastructure and open weights.
  - Link: https://www.youtube.com/watch?v=WA4_Q5pNqaY

- **tinybrowser** (Notable; repo_library; email) - An experimental Rust browser that speaks Chrome DevTools Protocol and WebDriver, so existing Playwright or Selenium automation could run against it, and it compiles to WebAssembly for embedding.
  - Link: https://github.com/tinybrowser-dev/tinybrowser?utm_source=tldrdev

- **Qwen4-35B-A3B GSQ-RCO GGUF Locally - 1.35x Faster with MTP** (Notable; model_release; youtube) - A quantized GGUF of Qwen4-35B-A3B with MTP speculative decoding, claimed 1.35x faster local inference, relevant if you run local open-weight models for agent workloads.
  - Link: https://www.youtube.com/watch?v=a2IIvKkxeis

- **Grok 4.8 teaser hints at December 9 release** (Notable; model_release; email) - Unverified teaser for a Grok 4.8 release on December 9, with no API or SDK details yet, so it's worth watching but not yet actionable for your Claude-centric stack.
  - Link: https://www.testingcatalog.com/grok-4-8-teaser-hints-at-december-9-release-date/?utm_source=tldrai

- **Are your tests slop?** (Notable; research; email) - Mutation testing shows agent-written tests hit 90-95% coverage yet still miss bugs, so verify test quality with mutation tools, not coverage alone.
  - Link: https://varoa.net/2026/12/07/are-your-tests-slop.html?utm_source=tldrdev

## 2026-12-08

- **Claude Code v2.1.336–2.1.339** (AI/Claude tooling) - Three releases in five days: `/plugin install <git address>`, background-running skills, org-managed hooks/status line, and stricter auto-mode behavior.
  - Why it matters: `claude -p` and SDK runs now exit 1 with `is_error: true` when auto mode can't check an action (opt out with `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1`), which can break CI/headless scripts. Skills can run in the background (`background: false` in frontmatter to opt out), and plugins install straight from a git address or `owner/repo`.
  - Link: https://code.claude.com/docs/en/changelog

- **nanolize (NVlabs)** (GitHub repo) - Rewrites a repository into a "nano" version with about half the code while preserving selected behaviors, to cut the tokens coding agents spend reading and editing it. Usable as a Claude Code/Codex/Gemini plugin or an MCP server.
  - Why it matters: Could lower agent cost and context pressure on large codebases; the 20%–99% token-reduction figures are the project's own benchmarks, so test on your repo first.
  - Link: https://github.com/NVlabs/nanolize
  - Safety note: Apache-2.0; published by NVIDIA's NVlabs org; pushed 2026-12-08; about 335 stars at creation week. Installs from unpinned `main` via git URL and adds an agent plugin, so review the source and avoid `unattended=on` on code you haven't reviewed. I could not inspect the package contents.

- **Anthropic and OpenAI joint statement on cryptography advances** (AI/Claude tooling, context) - Joint statement (Dec 5) on new cryptography weaknesses found while testing unreleased models, backing faster moves to post-quantum standards.
  - Why it matters: If you ask an AI assistant to implement crypto or TLS, prefer current vetted libraries and post-quantum-ready options.
  - Link: https://www.anthropic.com/news/joint-statement-cryptography

_Note: several brand-new GitHub repos with very high star counts (for example Blender MCP rewrites) were skipped because their star history could not be vouched for. Repo-level API access to anthropics/* was unavailable this run._

## 2026-12-08 (AKD)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; dev_tooling; github) - Claude Code v2.1.339 adds a cross-account session prompt and Remote Control/`/fork` in Code Mode, while anthropic-sdk-python v2.18.0 removes fields from the beta user profiles resource (trust_grants,…
  - Claude Code v2.1.339 adds Haiku 5.5 to /model on Bedrock, Vertex and Foundry
  - Claude Code v2.1.339 adds a warning that auto mode's built-in safety check is ending for direct and gateway sessions
  - Claude Code v2.1.339 adds Remote Control, /background and /fork to Code Mode, plus live output for running commands
  - Claude Code v2.1.339 adds CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1 to turn off the cross-account session dialog
  - Python SDK v2.18.0 removes trust_grants, external_id and external_user_onboarded_at from beta user profiles; policy_attestations added
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.339](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.18.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.18.0) (github)

- **Chrome will stop trusting popular HTTPS certificates in March** (Top pick; dev_tooling; email) - Chrome will distrust ECDSA P-256 CA certificates on March 15, so any site or internal service relying on those chains needs a certificate check and possible reissue before then.
  - Link: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/?utm_source=tldrnewsletter

- **I deleted 90% of my harness (And It Got Better) — Philipp Schmid, Google DeepMind** (Top pick; agents_mcp_skills; youtube) - Compares four agent harnesses on about 350 coding and terminal tasks, showing that a leaner Bash-centric setup can cut token cost without hurting accuracy, which bears directly on how you configure C…
  - Link: https://www.youtube.com/watch?v=AnUH-wLTizU

- **Stop Using MCP Clients? OpenAI's New File System Explained** (Top pick; agents_mcp_skills; youtube) - OpenAI's mcpfs exposes any MCP server as a read-only Bash-script folder, letting agents or cron jobs call MCP tools without an MCP client, with a noted 5-second timeout limit.
  - Link: https://www.youtube.com/watch?v=BEm11TZo1YU

- **Training reasoning models without annotated rationales** (Top pick; research; email) - It lets you train reasoning models from only question-answer pairs with no annotated rationales, which could reduce data-prep cost for custom fine-tuning.
  - Link: https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/?utm_source=tldrai

- **The first beta of Android 18** (Top pick; dev_tooling; email) - Android 18 beta 1 adds per-process memory limits and runtime GC changes that could affect background services, so test your apps early on the biweekly beta track.
  - Link: https://developer.android.com/blog/posts/the-first-beta-of-android-18?utm_source=tldrnewsletter

- **Freehand: The Bitter Lesson Comes to Agent Harnesses** (Top pick; agents_mcp_skills; email) - Freehand is a minimal agent harness (shell, memory, meter, model decides the rest) that reportedly beats first-party harnesses, which bears directly on how you choose and build agent scaffolding.
  - Link: https://microsoft.github.io/FreeHand/?utm_source=tldrai
  - Also covered by: [Microsoft just open-sourced a coding agent that beats Claude Code with one bash tool and a 200-word…](https://x.com/RoundtableSpace/status/2129829510375719231) (x)

- **liebridunin1973/meshmuse** (Top pick; repo_library; github) - An MCP bridge that lets external AI clients drive Blender scenes directly, relevant to your MCP and agent-tooling work and adoptable as a 3D-asset pipeline for your image and video stack.
  - Link: https://github.com/liebridunin1973/meshmuse

- **wasmdroid runs Android 17 (LineageOS 24) entirely in a browser tab. It compiles the real Linux kern…** (Top pick; repo_library; x) - Runs a full Android 17 build in-browser via WebAssembly and arm64 translation, MIT-licensed, but it's a 620 MB first load and unverified by its poster, so it's a curiosity rather than a tool to adopt…
  - Link: https://x.com/RoundtableSpace/status/2130116400723169317

- **keirioriawy1989/freelane** (Top pick; repo_library; github) - A 67-star repo offering a free OpenAI-compatible proxy to 13 models is adoptable this week, but its provenance and the sustainability of its "free" access are unverified, so route no sensitive code o…
  - Link: https://github.com/keirioriawy1989/freelane

- **After this week's encryption scare, someone released a free skill that makes your whole codebase qu…** (Top pick; agents_mcp_skills; x) - A free open-source Claude Code skill claims to auto-migrate a codebase to post-quantum cryptography, but the tweet gives no verification, so treat its test and security claims as unverified before ru…
  - Link: https://x.com/RoundtableSpace/status/2129882359235297516

- **machina-exm/machinas-ugc-studio** (Top pick; repo_library; github) - Relevant to your AI image/video tooling and agent-skills interests: an open-source local UGC video production studio that ships four reusable agent skills, so you could adopt the skill definitions or…
  - Link: https://github.com/machina-exm/machinas-ugc-studio

- **Benchmarking the benchmarks** (Notable; research; email) - Official benchmark verifiers reportedly misjudge many solutions (about 30% valid ones failed, 21% faulty ones passed), so leaderboard rankings for coding and agent models like Terminal-Bench may be u…
  - Link: https://fidian.ai/blog/benchmarking-the-benchmarks/?utm_source=tldrai

- **Catch token misuse with Agent Anomaly Detection** (Notable; agents_mcp_skills; email) - Relevant to agent security and cost control: Google's private-preview detector flags token-abusive agent sessions (looping, output inflation) and reportedly raised recall from 29% to 76% in a simulat…
  - Link: https://developers.googleblog.com/catch-token-misuse-with-agent-anomaly-detection/?utm_source=tldrdev

- **Stop Micro-managing Your Agents** (Notable; agents_mcp_skills; youtube) - This video argues that human approval of agent commands is no longer a safety layer, citing Anthropic's auto mode study where manual approvers caught only about 14% of dangerous commands, and propose…
  - Link: https://www.youtube.com/watch?v=aMRrKa24V84

- **One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt, Helen’s Foundry** (Notable; agents_mcp_skills; youtube) - Shows how to finish agent-driven code migrations using ast-grep rules and temporary skills so the codebase doesn't end up with two incompatible patterns, directly relevant to Claude Code and agent wo…
  - Link: https://www.youtube.com/watch?v=BLXKd0IUqM8

- **Running a 1.1T Model on 4x B300: Setup Time, Real Cost, Real Code** (Notable; model_release; youtube) - Walkthrough of self-hosting a 1.1T-parameter model on 4x B300 GPUs on Runpod, with real boot time, VRAM use, and per-task GPU cost, though it's sponsored and light on engineering depth.
  - Link: https://www.youtube.com/watch?v=KRywOY-g8Bs

- **How to build a Claude Code harness with hooks and tests** (Notable; agents_mcp_skills; email) - A practical seven-layer Claude Code setup (hooks, stop hook, verifier subagent) you could adopt in a week, though its benefit is only lightly validated, with a single unverified comparison showing hi…
  - Link: https://blog.logrocket.com/build-claude-code-harness-hooks-and-tests/?utm_source=tldrdev

- **Void adds Workflows** (Notable; dev_tooling; email) - Void's new Workflows give typed, durable multi-step background jobs with per-step retries and sleeps, a direct fit for agent orchestration patterns you'd otherwise hand-roll.
  - Link: https://threadreaderapp.com/thread/2129132962159427721.html?utm_source=tldrdev

- **Qwen4 vs Qwen3.6: Which One Should Run Your Coding Agent?** (Notable; research; youtube) - A local-hardware comparison of Qwen4 and Qwen3.6 (both 35B-A3B) on a 24 GB GPU via Ollama, useful for picking a self-hosted model for a coding agent.
  - Link: https://www.youtube.com/watch?v=7ayAbBTyRUo

## 2026-12-07

- **Claude Code 2.1.335–2.1.337** (AI/Claude tooling) - Dec 3–4 releases: `claude mcp add --web` (adds a remote MCP server as a claude.ai connector), `/plugin install <git address>`, an `Interrupt` hook event, "Run in background" for skills, and admin-managed hooks/status lines.
  - Why it matters: easier plugin/MCP distribution; note that auto mode in `claude -p`/SDK runs now exits 1 with `is_error: true` when an action couldn't be checked (opt out with `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1`), which can break CI scripts.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Managed Agents on Amazon Bedrock (beta)** (AI/Claude tooling) - Announced Dec 1: AWS operates the service, bills usage, and controls access via IAM.
  - Why it matters: lets teams on AWS run server-hosted agents under existing IAM/billing governance.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Terraform provider for Claude Platform (beta)** (AI/Claude tooling) - Dec 3: manage Claude Platform resources as code via `anthropics/anthropic` in the Terraform Registry.
  - Why it matters: reproducible, reviewable infra for workspaces/keys in IaC pipelines.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **File checks for Inference hooks (beta, Enterprise)** (AI/Claude tooling) - Dec 4: an org's security server can allow/deny files uploaded on claude.ai before storage.
  - Why it matters: DLP/compliance gating for enterprise rollouts.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Sonnet 4.5 retired** (AI/Claude tooling) - Nov 30: `claude-sonnet-4-5` requests now error; Anthropic recommends Sonnet 5.5.
  - Why it matters: grep your code/configs for the old model ID and migrate.
  - Link: https://platform.claude.com/docs/en/release-notes/api

(No GitHub repos included today: the candidate checked, open-gitagent/gitagent, recommends a `curl | sh` install and I couldn't verify its contributor history or last commit, so it was skipped.)

## 2026-12-06 (AKD)

- **Machine Trust — CJ Avilla, Anthropic** (Top pick; agents_mcp_skills; youtube) - A practical framework for constraining Claude Managed Agents with credentials, network limits, signed policy ceilings, and session reviews, directly relevant to agent security work.
  - Link: https://www.youtube.com/watch?v=_uyN-ie7L9g

- **If your Claude Code feels slow, your hooks might be why. One developer cut every bash call from 251…** (Top pick; agents_mcp_skills; x) - Claude Code hooks that run on every tool call add real latency, and this post reports concrete fixes: a compiled binary cut per-call hook time from 251ms to 4ms.
  - Link: https://x.com/RoundtableSpace/status/2129557719816491108

- **synvia-corp/Open-Higgsfield** (Top pick; repo_library; github) - Open-source, MIT-licensed, self-hostable AI image/video studio with an MCP server, relevant to your ComfyUI and video tooling if you want a local option.
  - Link: https://github.com/synvia-corp/Open-Higgsfield

- **Jane Street just open-sourced the skill they use to turn AI into a strict personal tutor. The skill…** (Top pick; agents_mcp_skills; x) - A Claude Code-compatible open-source "socratic-tutor" skill that teaches by questioning and spaced review, adoptable in minutes, though the Jane Street attribution is unverified from this post alone.
  - Link: https://x.com/RoundtableSpace/status/2129504871510692221

- **You can now point an AI agent at a game and it builds a bot to play it. Game Autoresearch is an ope…** (Top pick; agents_mcp_skills; x) - A Claude Code skill that turns a game into a simulator and trains a bot in it, with a replay viewer, making it a concrete agent-driven workflow you could try this week.
  - Link: https://x.com/RoundtableSpace/status/2129519971608768968

- **Cloudflare workerd Clustering for Self-Hosting** (Top pick; dev_tooling; email) - Cloudflare's workerd can now run as a self-hosted cluster with Durable Objects backed by R2, S3, or GCS, which opens a Workers-compatible deployment path outside Cloudflare's network (experimental).
  - Link: https://developers.cloudflare.com/changelog/post/2026-12-03-workerd-self-hosted-durable-objects/?utm_source=tldrdev

- **Inference Engineering for Coding Agents — Philip Kiely, Baseten** (Top pick; research; youtube) - This talk covers practical inference optimizations for coding agents (model routing, prefix caching, session affinity, agent-driven kernel tuning) that a solutions engineer could apply to agent cost…
  - Link: https://www.youtube.com/watch?v=u-Gy1PQ4dYw

- **kuraneko1/gemini-desktop-commander-mcp** (Top pick; agents_mcp_skills; github) - An MCP bridge that lets Gemini drive Desktop Commander via an OAuth proxy, relevant to anyone wiring MCP servers across models and to agent security and sandboxing; note the 30-day token lifetime and…
  - Link: https://github.com/kuraneko1/gemini-desktop-commander-mcp

- **The guy who built Claude Code gave a 30-minute talk on using it. The best parts: → Start by asking …** (Top pick; agents_mcp_skills; x) - A practical workflow digest from the Claude Code creator's talk: plan-first prompting, a short shared CLAUDE.md, parallel git worktree sessions, and claude -p in CI, all adoptable immediately.
  - Link: https://x.com/RoundtableSpace/status/2129489772565377477

- **SignuDoc** (Top pick; repo_library; email) - An MIT-licensed, self-hostable e-signature app that deploys to your own Vercel account, which fits your React/Vercel stack and offers an adoptable alternative to paid signing services.
  - Link: https://github.com/NYLLON-SOFTWARE/SignuDoc?utm_source=tldrdev

- **DeepSeek could limit its most powerful models** (Top pick; model_release; email) - DeepSeek says it may withhold open-weight releases of its most capable models if cyberattack and other risks match leading frontier models, which could shrink the open-model options for agent builder…
  - Link: https://www.wsj.com/tech/ai/deepseek-could-limit-its-most-powerful-models-citing-cyberattacks-7ba7c756?st=TREZ5G&reflink=desktopwebshare_permalink&utm_source=tldrai

- **In-browser LLM router without exposing API keys to every page** (Top pick; dev_tooling; email) - A browser-side LLM router that keeps provider keys out of page code without a backend proxy, with a working demo, relevant to building agent-backed web apps.
  - Link: https://aifoc.us/in-browser-ai-router/?utm_source=tldrnewsletter

- **USearch v3** (Notable; dev_tooling; email) - USearch v3 adds a vector search engine that runs across CPUs, GPUs, and SSDs, relevant to anyone building retrieval or agent memory on modest hardware.
  - Link: https://www.unum.cloud/blog/usearch-v3-for-cpus-gpus-ssds?utm_source=tldrnewsletter

- **Cloudflare Targets Full Post-Quantum by 2027** (Notable; industry_business; email) - Cloudflare now targets full post-quantum encryption by 2027 and reports 73% of browser traffic already uses it, so check your TLS and crypto dependencies for compatibility.
  - Link: https://blog.cloudflare.com/project-quantum-leap/?utm_source=tldrdev

- **Video.js Closes External Pull Requests** (Notable; repo_library; email) - Video.js has stopped accepting outside pull requests because most were AI-generated and reviewers struggled to tell what the agent had been asked to do, so contributors must file issues instead.
  - Link: https://videojs.org/blog/closing-external-pull-requests?utm_source=tldrdev

- **Getting started with dots** (Notable; agents_mcp_skills; youtube) - OpenAI's "dots" is a proactive ChatGPT assistant that works between chats and connects to email and calendar, so it's relevant mainly as a consumer agent pattern to watch, not a dev tool.
  - Link: https://www.youtube.com/watch?v=HyOg_PdrvGg

- **Qwen4 35B-A3B vs Inkling 2 Mini: 6 Real Tests, One Clear Winner** (Notable; research; youtube) - A hands-on comparison of Qwen4 35B-A3B against Inkling 2 Mini across six tasks, including bug fixing, useful for choosing a local or open model for coding work.
  - Link: https://www.youtube.com/watch?v=AMtUYlYybSw

## 2026-12-06

- **Claude Code 2.1.335 - 2.1.337** (AI/Claude tooling) - Three releases Dec 3-4 adding MCP, plugin and harness-audit features.
  - Why it matters: `claude mcp add --web` registers a remote MCP server as a claude.ai connector; `/plugin install <git address>` installs plugins straight from a git repo; `/claude-api harness-audit` flags agent harness code written for older models; a new `Interrupt` hook event fires when a turn is interrupted. Also: `claude -p`/SDK runs now exit 1 with `is_error: true` when auto mode could not check an action (opt out with `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1`), which can break unattended CI scripts.
  - Link: https://code.claude.com/docs/en/changelog

- **ChromeDevTools/chrome-devtools-mcp** (GitHub repo) - MCP server and CLI that lets coding agents control and inspect a live Chrome browser.
  - Why it matters: lets an agent debug, inspect and verify web UIs it builds. Appeared on GitHub daily trending (about 61k stars, about 405 gained that day, per the trending page).
  - Link: https://github.com/ChromeDevTools/chrome-devtools-mcp
  - Safety note: Apache-2.0; published under the official ChromeDevTools org. I could not read the last-commit date or release info from the fetched page, so check the repo before relying on it.

## 2026-12-05 (AKD)

- **Release notes: servers** (Top pick; agents_mcp_skills; github) - Reference MCP server packages shipped v2.7.0 with a 32-advisory security fix set, so pinned versions should be upgraded promptly.
  - The filesystem server (2.4.2) and related packages fix 32 security advisories; upgrade if you run them.
  - The Git and fetch Python servers moved to version 2026.12.5 on PyPI, so pin or update accordingly.
  - The release notes are truncated, so specific advisory details and any breaking changes cannot be confirmed from this text.
  - Link: https://github.com/modelcontextprotocol/servers/releases
  - Also covered by: [modelcontextprotocol/servers v2.7.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0) (github)

- **Someone built honeypots that turn the attack itself into code execution inside the AI agent's own c…** (Top pick; agents_mcp_skills; x) - Describes a honeypot design that turns attacker-style probing by AI agents into code execution in the agent's own container, with 33 of 36 runs hooked, notable for agent security without prompt injec…
  - Link: https://x.com/RoundtableSpace/status/2129074536213516554

- **Announcing ArkType 3.0** (Top pick; dev_tooling; email) - ArkType 3.0 can precompile schemas and reportedly beats Zod 4 on benchmarks, with an agent skill for Zod migrations, which is a low-effort evaluation for TypeScript validation.
  - Link: https://arktype.io/docs/blog/3.0?utm_source=tldrdev

- **Introducing Laravel Go** (Top pick; dev_tooling; email) - Laravel Go is a first beta of a PHP-style framework on Go's net/http, and new apps ship with agent skills, which is relevant if you're evaluating agent-guided scaffolding outside your current stack.
  - Link: https://laravel.com/blog/introducing-laravel-for-go?utm_source=tldrdev

- **The biggest open voice AI yet just dropped, and it's free to use. Haru-122B talks and listens at th…** (Top pick; model_release; x) - An open-weight (Apache 2.0) 122B full-duplex voice model with voice cloning and 9 languages, usable for local or self-hosted voice agents, though the claims are unverified and come from a social post.
  - Link: https://x.com/RoundtableSpace/status/2129134933796884759

- **Introducing mid-conversation instructions in the Gemini API** (Top pick; dev_tooling; email) - Gemini API now lets you change system instructions or tools mid-conversation without invalidating the prompt cache, which matters if you build agents that switch modes or tool sets.
  - Link: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/?utm_source=tldrai

- **Introducing TanStack Oracles** (Top pick; agents_mcp_skills; email) - Introduces a tool for defining expected behavior so coding agents can test implementations against it, reportedly finding bugs in over 100 repos, relevant to agentic coding workflows.
  - Link: https://tanstack.com/blog/introducing-tanstack-oracles?utm_source=tldrdev

- **AI agents just built a full Linux-compatible kernel from scratch in Rust in 7 hours. It runs real L…** (Top pick; repo_library; x) - Relevant to the agentic-coding interest, but the 7-hour, full-kernel claim is unverified, so treat it as a demo to check against the linked repo before drawing conclusions.
  - Link: https://x.com/RoundtableSpace/status/2129157583437242702

- **[AINews] Anthropic joins OpenAI and MAI to shows its Pretraining Curve.** (Top pick; research; web) - Anthropic published its pretraining-loss curve for Claude 1 through three unreleased models, and argues post-training, not base loss, drives capability gains, relevant to model-selection reasoning.
  - Link: https://latent.space/p/ainews-anthropic-joins-openai-and-mai-to-shows-its-pretraining-curve/

- **OpenRouter has endpoints labelled GPT-4 and GPT-3.5, but I found out they actually go to GPT-4.1 mi…** (Top pick; model_release; x) - Labels on OpenRouter's GPT-4 and GPT-3.5 endpoints actually route to GPT-4.1 mini and 4o, so anyone pinning those names for reproducibility may be benchmarking the wrong model.
  - Link: https://x.com/emollick/status/2129268121307414610

- **The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran** (Top pick; agents_mcp_skills; youtube) - Relevant to agent-grounding work: it argues against wiring agents straight into scattered systems and proposes the AGENTS schema as a standard way to expose database metadata to them.
  - Link: https://www.youtube.com/watch?v=jluFLznjXSo

- **Judgement Is the Last Job — Ishaan Dey, Google DeepMind** (Top pick; agents_mcp_skills; youtube) - A DeepMind talk on shipping Google Antigravity, covering agent swarms, plugins, and the agent manager interface, relevant to agentic coding workflow design.
  - Link: https://www.youtube.com/watch?v=JNcLmpm7Gds

- **There were two seperate discoveries, the lattice one that seemed overhyped & "weaknesses in some of…** (Top pick; research; x) - It flags that the recent quantum-cryptography finding is a separate, real weakness in internet crypto, and the US government now recommends moving to post-quantum cryptography within months, a concre…
  - Link: https://x.com/emollick/status/2129275970515263620
  - Also covered by: [Joint statement from OpenAI and Anthropic on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography) (web)

- **okimesem1983/blender-ai-mcp-addon** (Top pick; agents_mcp_skills; github) - An 849-star open-source Blender addon exposing an MCP server, so Claude or other agents can drive scene tools and bpy scripting, relevant to MCP and 3D tooling.
  - Link: https://github.com/okimesem1983/blender-ai-mcp-addon

- **ethanplusai/designtaste** (Top pick; agents_mcp_skills; github) - A zero-auth MCP server exposing curated website design inspiration lets your Claude Code agents pull design references directly, a quick win for your personal site work.
  - Link: https://github.com/ethanplusai/designtaste

- **Rex Is Now Available to Everyone** (Notable; agents_mcp_skills; email) - Rex, a terminal frontend with a multiplexer backend that lets agents and scripts drive the terminal, is now generally available, which is directly useful for agent-driven coding workflows.
  - Link: https://www.superlogical.com/updates/rex-available-to-everyone?utm_source=tldrnewsletter

- **tsrs** (Notable; repo_library; email) - A Rust drop-in for the TypeScript 7 compiler and language server, aiming for full conformance with lower memory use and faster type checking, which matters for a React/Vite/TypeScript stack if it rea…
  - Link: https://github.com/oxc-project/tsrs?utm_source=tldrdev

- **A Field Guide to Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid, Datadom** (Notable; agents_mcp_skills; youtube) - A field guide mapping eight agent architectures (compaction, sandboxes, orchestrators, verification) with practical advice on collecting production traces before building open-ended agents.
  - Link: https://www.youtube.com/watch?v=QMtY2ZVLyUY

- **note inc. Boosts Modern Web Guidance Adherence** (Notable; agents_mcp_skills; email) - Relevant to your agentic coding work: a case study showing a guidance layer raised coding agents' adherence to in-house UI components from about 61% to 94%, a concrete pattern for steering agents tow…
  - Link: https://developer.chrome.com/blog/mwg-with-internal-component?utm_source=tldrdev

- **Devin Gets a GPU** (Notable; dev_tooling; email) - Devin's cloud sessions can now run on dedicated Nvidia T4 GPUs, which matters only if you're running GPU workloads like ML training or image/video rendering through an autonomous coding agent.
  - Link: https://devin.ai/blog/devin-gets-a-gpu?utm_source=tldrai

- **Client delegation** (Notable; dev_tooling; youtube) - Shows how to use client delegation and sideband connections to control what context GPT-Live sends to a backend and returns results, relevant to building agentic apps on the Realtime API.
  - Link: https://www.youtube.com/watch?v=_ilyEipQSSA

## 2026-12-05

- **Claude Code v2.1.335 / v2.1.336** (AI/Claude tooling) - Adds `claude mcp add --web`, a new `Interrupt` hook event, and org-managed hooks/status line for enterprise.
  - Why it matters: `claude mcp add --web <server-url>` registers a remote MCP server as a claude.ai connector straight from the terminal (paid plans). The `Interrupt` hook reports whether a person, another session or the system stopped a turn, which helps with cleanup and audit automation. `/claude-api harness-audit` flags agent harness code written for older models. Unattended runs can now cap a subagent's wait at usage limits via `CLAUDE_CODE_RETRY_WATCHDOG_MAX_SUBAGENT_MODEL_LIMIT_WAIT_MS`.
  - Link: https://github.com/anthropics/claude-code/releases

- **anthropic-sdk-python v2.16.0 / v2.17.0** (AI/Claude tooling) - Managed Agents on Amazon Bedrock, concurrent session tool calls, a hardened bash tool, and breaking stream-error changes.
  - Why it matters: v2.16.0 adds `max_concurrent_calls` to the session tool runner, raises the bash tool timeout to 295 s, and caps its output at 30k characters. v2.17.0 raises `anthropic.APIConnectionError` or `APITimeoutError` instead of `httpx2` errors on dropped streams, so update any `except` clauses. It also keeps field descriptions beside `$ref` in structured-output schemas, which invalidates affected prompt caches. Middleware now sees default headers and credentials, so redact `authorization` in logs.
  - Link: https://github.com/anthropics/anthropic-sdk-python/releases

_No GitHub repos reported today: repo-level vetting (license, contributor history, code) was not possible from this session, so nothing was vouched for._
## 2026-12-04 (AKD)

- **MiniMax M4** (Top pick; model_release; email) - A new 1M-token-context multimodal model at $0.80 per million input tokens, usable via API, so worth benchmarking against Claude for coding and agent workloads.
  - Link: https://www.minimax.io/blog/m4?utm_source=tldrai
  - Also covered by: [MiniMax Launches M4: 2.74 Trillion Open Model: Hands-on Testing](https://www.youtube.com/watch?v=EWm05QhAvoA) (youtube)
  - Also covered by: [MiniMax M4 just dropped: 2.74T parameters, 66B active, 1M context. It runs at 100 tokens a second f…](https://x.com/RoundtableSpace/status/2128863142797083031) (x)

- **Welcome Qwen 4: Cutting-edge intelligence on-device** (Top pick; model_release; email) - A 35B-total, 3.8B-active multimodal MoE with a 1M-token context that runs on-device, so it's worth testing for local agent and coding workloads alongside your Claude stack.
  - Link: https://huggingface.co/blog/qwen4?utm_source=tldrai
  - Also covered by: [Qwen4 35B-A3B: The MoE Everyone Was Waiting For, Tested Locally](https://www.youtube.com/watch?v=6IoICfzVB8M) (youtube)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; agents_mcp_skills; github) - Claude Code v2.1.337 adds `/plugin install ` and background skill runs, while the Python SDK v2.17.0 changes retry behavior on dropped response bodies, so check any retry logic you rely…
  - Claude Code v2.1.337: `/plugin install` accepts git addresses or owner/repo to install and use plugins immediately.
  - Claude Code v2.1.337: Skills can run in the background in Desktop, cloud and Remote Control sessions (not third-party providers).
  - Claude Code v2.1.337: MCP server details passed to hooks now include `built_in`, marking Claude Desktop's own servers.
  - Claude Code v2.1.336: Enterprise Admin Console-managed orgs can deliver hooks and a status line through settings.
  - Claude Code v2.1.336: Bedrock proxy sign-in via `/login` now supported, after an admin registers the callback address.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.337](https://github.com/anthropics/claude-code/releases/tag/v2.1.337) (github)
  - Also covered by: [anthropics/claude-code v2.1.336](https://github.com/anthropics/claude-code/releases/tag/v2.1.336) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.17.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.17.0) (github)

- **The Anthropic Terraform provider is now in public beta. Define Claude Managed Agents, workspaces, a…** (Top pick; dev_tooling; x) - The Anthropic Terraform provider is in public beta, letting you define Claude Managed Agents, workspaces, and members as versioned infrastructure code reviewed via terraform plan.
  - Link: https://x.com/ClaudeDevs/status/2128621163396088106

- **Native Languages in Next.js** (Top pick; dev_tooling; email) - Next.js 16.5 adds experimental route.go files and a Go-based `next start` server, which could matter for anyone deploying Next.js apps and considering Go-native routes.
  - Link: https://nextjs.org/blog/native-languages-in-nextjs?utm_source=tldrdev

- **Inside Artificial Analysis v5: How the AI Leaderboard Got Rebuilt** (Top pick; research; web) - Artificial Analysis rebuilt its Intelligence Index v5 with 60% of weight on private or held-out evals, so older public-benchmark scores may not compare directly. Also worth a look: its new open-sourc…
  - Link: https://latent.space/p/inside_artificial_analysis_v5_how_the_ai_leaderboard_got_rebuilt/

- **Prelude 9B: the first open model from OpenEuroLLM** (Top pick; model_release; email) - Prelude 9B is a dense, text-only, non-instruction-tuned base model with Qwen 3 architecture, so it is a raw foundation for fine-tuning rather than a drop-in chat or agent model.
  - Link: https://openeurollm.eu/blog/prelude-announcement?utm_source=tldrai

- **Google just released MedGemma 2, its most advanced open model for health AI. It's built on Gemma 4 …** (Top pick; model_release; x) - Google's open medical model MedGemma 2 (built on Gemma 4, multimodal) is adjacent to the reader's stack, but it is domain-specific and off their core interests, so only a passing signal.
  - Link: https://x.com/RoundtableSpace/status/2128742347177656500
  - Also covered by: [Introducing MedGemma 2](https://blog.google/innovation-and-ai/technology/health/medgemma-2/?utm_source=tldrai) (email)

- **Claude Code 2.1.336 just shipped with 182 CLI changes. >⁠Status line now shows context usage >⁠Admi…** (Top pick; dev_tooling; x) - Claude Code 2.1.336 adds a status line showing context usage and enforces Admin Console hooks and settings, letting you anticipate compaction before context is wiped.
  - Link: https://x.com/RoundtableSpace/status/2128840494914605512

- **Fighting Slop — Ankit Jain, Aviator** (Top pick; agents_mcp_skills; youtube) - This talk gives a concrete six-step framework for reviewing AI-generated pull requests by checking intent and evidence instead of raw diffs, which applies directly to Claude Code workflows.
  - Link: https://www.youtube.com/watch?v=Hs6nyeN5-bw

- **We've shipped many small improvements to the Claude Code desktop app lately! Here's what's new. Fir…** (Top pick; dev_tooling; x) - Claude Code desktop can now draft and edit CLAUDE.md, memory, and settings.json in-app, which lowers the setup cost for project configuration.
  - Link: https://x.com/ClaudeDevs/status/2128934718662172914

- **More than 40% of pull requests on GitHub now start with an AI agent's first draft. In March it was …** (Top pick; industry_business; x) - Claims over 40% of GitHub PRs now start from an AI agent draft (up from 17% in March), and suggests a concrete verification habit: have the agent reproduce the bug first, then prove the fix in the pr…
  - Link: https://x.com/RoundtableSpace/status/2128810295154139634

- **CityChampionBoutique/orca-community** (Top pick; agents_mcp_skills; github) - A community fork of Orca that orchestrates multiple coding agents (Claude Code, Codex, and others) across desktop, mobile, and remote runtimes, relevant to agentic workflow tooling, though the fork's…
  - Link: https://github.com/CityChampionBoutique/orca-community

- **846652073ab-eng/agent-event-hooks** (Top pick; agents_mcp_skills; github) - Adds hooks and guardrails around agent events, which maps directly onto Claude Code and Agent SDK hook/permission workflows if you want to add sandboxing or deferred triggers without writing custom m…
  - Link: https://github.com/846652073ab-eng/agent-event-hooks

- **ForceCarpenterHearth/freellmapi-hub** (Top pick; repo_library; github) - A free, OpenAI-compatible proxy aggregating 87 free LLM providers behind one /v1 endpoint could let you swap models in existing Claude-adjacent or OpenAI-SDK code for testing, though free-tier reliab…
  - Link: https://github.com/ForceCarpenterHearth/freellmapi-hub

- **Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory** (Top pick; agents_mcp_skills; youtube) - Shows a concrete workflow for delegating multi-step coding projects to agents with shared context, planning, and PR-level review, plus a public skills repo to try.
  - Link: https://www.youtube.com/watch?v=OU0iA4Xo3Xw

- **AvalancheTurkey/Claude-BugHunter-Lite** (Top pick; agents_mcp_skills; github) - A Claude Code skill bundle for bug hunting and red-team work, trimmed to 25 skills with offline pattern packs, directly relevant to agent security and skill-based workflows.
  - Link: https://github.com/AvalancheTurkey/Claude-BugHunter-Lite

- **scarletdonorhovel/kiri-agent-extended** (Top pick; repo_library; github) - A community fork of kiri, a Rust open-source agent, adding provider support, memory plugins, and a Windows build; check its provenance and code before adopting, since it's an unvetted fork.
  - Link: https://github.com/scarletdonorhovel/kiri-agent-extended

- **OpenSRE is an open-source framework for building AI agents that investigate infrastructure issues a…** (Top pick; agents_mcp_skills; x) - An open-source framework for building agents that investigate infrastructure incidents and find root causes, with a clone-and-configure quick start, relevant to agent infrastructure and adoptable wit…
  - Link: https://x.com/RoundtableSpace/status/2128629100705423401

- **Beingmogutter/t3code-extended** (Top pick; repo_library; github) - A community fork of t3code that lets you drive Claude Code, Codex and other coding agents remotely from a phone or another computer, useful for agentic workflows but a third-party codebase to vet bef…
  - Link: https://github.com/Beingmogutter/t3code-extended

- **AI systems are the fastest-growing target for threat actors** (Notable; agents_mcp_skills; email) - Exploit attempts against AI infrastructure (inference servers, model gateways, MCP servers) rose about 800% in 2026, so harden any MCP servers and gateways you expose before someone else tests them.
  - Link: https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence?utm_source=tldrai

- **Containing AI agents with honeytokens** (Notable; agents_mcp_skills; email) - Anthropic's honeytoken approach to catching agents that overreach their sandbox is directly relevant to anyone running agentic coding tools and wanting concrete containment patterns they could adapt.
  - Link: https://www.anthropic.com/research/honeytokens?utm_source=tldrai

- **The bitter lesson for agent memory** (Notable; research; email) - Argues that letting agents query their own raw event logs with SQL and search can match or beat specialized memory systems, which is a design choice you could test in your own agent setup this week.
  - Link: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory?utm_source=tldrai

- **Build a Coding Agent Harness From an Empty Loop — Tejas Kumar, IBM** (Notable; agents_mcp_skills; youtube) - A hands-on walkthrough of building a coding agent harness from scratch (tools, permissions, budgets, compaction, subagents), directly useful for anyone designing agent infrastructure with Claude Agen…
  - Link: https://www.youtube.com/watch?v=hUCn9ZnXujQ

- **Built-in delegation with Responses** (Notable; dev_tooling; youtube) - OpenAI's GPT-Live lesson covers built-in delegation to the Responses API, relevant if you build realtime voice agents that hand off tool-heavy work to a backend.
  - Link: https://www.youtube.com/watch?v=KaJxrRVUeDE

- **Evolution of voice agents** (Notable; model_release; youtube) - This is an OpenAI course lesson comparing cascaded voice pipelines with GPT Realtime and GPT-Live, which matters for anyone building voice agents who may need to migrate off a speech-to-text, LLM, te…
  - Link: https://www.youtube.com/watch?v=iuVLXY4x9ic

- **I Built a React Tool to Trace Where a 464 ms Click Spent Its Time** (Notable; repo_library; email) - It's a React-focused open-source tool that attributes slow INP click latency to a handler, render, or layout cause, useful for diagnosing performance in React and Vite apps, though its results are le…
  - Link: https://hackernoon.com/i-built-a-react-tool-to-trace-where-a-464-ms-click-spent-its-time?utm_source=tldrdev

- **EL4CTEO/rust-blender-mcp** (Notable; agents_mcp_skills; github) - A Rust reimplementation of a Blender MCP server claiming 20x faster tool calls, relevant if you drive 3D tooling from Claude Code or the Agent SDK.
  - Link: https://github.com/EL4CTEO/rust-blender-mcp

- **Build your first voice application with GPT-Live** (Notable; dev_tooling; youtube) - A hands-on OpenAI lesson on building a browser voice app with GPT-Live, covering WebSocket vs WebRTC transport and a sideband server connection, directly relevant to the Claude/API builder's workflow.
  - Link: https://www.youtube.com/watch?v=KNXW7mRK0WE

- **Deep Dive on Grok Bot 1.0 — Lauren Tan & Matt Palmer, SpaceXSI** (Notable; agents_mcp_skills; web) - A Cursor-internal "Grok Bot" that joins meetings and Slack threads and hands work to coding agents, relevant to agentic workflow design, though details are a talk recap rather than a released tool.
  - Link: https://latent.space/p/deep_dive_on_grok_bot_1_0_lauren_tan_matt_palmer_spacexsi/

## 2026-12-04

Quiet feed: only one item cleared verification. Repos checked this run (e.g. wrong-nebula/forma, luka0x12/Lyra) were skipped because I couldn't verify project age, contributor history, or a credible star trend.

- **Claude Code v2.1.336 and v2.1.334** (AI/Claude tooling) - Two new Claude Code releases (Dec 3 and Dec 1) alongside v2.1.335, which yesterday's entry covered.
  - Why it matters: `/code-review` now follows folder-level REVIEW.md files, so you can put per-directory review rules in the repo. A new `Interrupt` hook event (v2.1.335) fires when a turn is interrupted. Hooks and status lines can now come from org-managed settings. Auto mode reviews more Bash and PowerShell commands. Auto-compact's default window is about 400K on most 1M models. Grep now applies fewer ignore files, so it can surface files it used to hide; check that your agent searches don't pick up noise. WebFetch gives up after 30s of silence (`CLAUDE_CODE_WEBFETCH_SILENCE_MS`).
  - Link: https://code.claude.com/docs/en/changelog

## 2026-12-03 (AKD)

- **Amazon Ergo** (Top pick; model_release; email) - Amazon's first open-weights model targets coding and agents at $1/$3 per million tokens on Bedrock, with weights on Hugging Face, so it's worth benchmarking against your current agent backends.
  - Link: https://www.aboutamazon.com/amazon-ergo?utm_source=tldrai
  - Also covered by: [Amazon's New AI Recipe: Open-Weight Models and Chips](https://www.wsj.com/tech/ai/amazons-new-ai-recipe-open-weight-models-and-chips-made-to-run-them-26cef69f?st=5GCmhG&reflink=desktopwebshare_permalink&utm_source=tldrnewsletter) (email)

- **You can now build with Claude Managed Agents on Amazon Bedrock, in public preview. Your agents run …** (Top pick; agents_mcp_skills; x) - Claude Managed Agents are now in public preview on Amazon Bedrock, so agents can run under existing AWS IAM policies, audit logs, and infrastructure, with bash and file-editing tools executing in the…
  - Link: https://x.com/ClaudeDevs/status/2128168040353407364

- **Gemini 4 Live and Gemini 4 Live Translate** (Top pick; model_release; email) - Gemini 4 Live's voice model and live translation API are new options for real-time voice agents, though the reader's stack centres on Claude, so it's only worth a look for voice-agent work.
  - Link: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/?utm_source=tldrai

- **Release notes: claude-code** (Top pick; dev_tooling; github) - Adds `claude mcp add --web` for one-command remote MCP connectors and click-to-view file paths, but also a new hook rule: `../` escapes now fail in cloud sessions and can block shell commands.
  - Adds `claude mcp add --web` to register a remote MCP server as a claude.ai connector from the terminal (paid plans)
  - Tab completion for `/model`, `/effort`, `/mcp`, `/advisor`, `/tui`, `/color`; Enter runs typed input unless arrowed to a row
  - Click a file path in a reply or tool row to open it beside the chat at the named line (fullscreen, git repo, 110+ columns)
  - Cloud sessions now load plugins and skills from a repository's `.claude/skills`
  - Hooks using `../` to reach outside their plugin folder now fail in cloud sessions and can block shell commands
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.335](https://github.com/anthropics/claude-code/releases/tag/v2.1.335) (github)

- **A new model claims to be 20x cheaper than Claude Sonnet, with a 4 million token context window. Sub…** (Top pick; model_release; x) - Claims a non-Transformer model at $0.10/$0.50 per million tokens with a 4M context, but these are the vendor's own benchmarks with no independent verification yet, so treat as unproven and evaluate b…
  - Link: https://x.com/RoundtableSpace/status/2128364859670581625

- **What to Make of the NSA Advisory** (Top pick; industry_business; email) - The NSA advisory urges moving off 256-bit elliptic curves and P-384 toward ML-DSA and ML-KEM now, a migration risk for any TLS or signing code you ship.
  - Link: https://words.filippo.io/nsa-advisory/?utm_source=tldrnewsletter
  - Also covered by: [[AINews] NSA, Frontier Labs, and Hyperscalers Raise Highest Alert to Move to Post-Quantum Cryptography Now](https://latent.space/p/ainews-nsa-frontier-labs-and-hyperscalers-raise-highest-alert-to-move-to-post-quantum-cryptography-n/) (web)

- **RightNow Mini** (Top pick; model_release; email) - An Apache 2.0 coding model that runs about 2.8x faster on one GPU and scores 92/100 on SWE-bench Verified in deep mode, so it's worth benchmarking locally against your agent workflows.
  - Link: https://huggingface.co/RightNowAI/RightNow-Mini?utm_source=tldrai

- **Claude as the trusted issuer for auto-connect is now generally available on Team and Enterprise pla…** (Top pick; agents_mcp_skills; x) - Claude is now a GA trusted issuer for MCP auto-connect on Team and Enterprise, so plugins can add it to skip manual per-user connection setup.
  - Link: https://x.com/ClaudeDevs/status/2127839008151736748

- **Forma is a 1.2 MB pure-Rust rewrite of headless Blender built for AI agents, replacing a 953 MB ins…** (Top pick; agents_mcp_skills; x) - A pure-Rust, MCP-served headless Blender alternative with a 4-tool surface, MIT-licensed and runnable via npx, so it's a quick agent-tooling trial, though early (7 stars) and benchmark claims are sel…
  - Link: https://x.com/RoundtableSpace/status/2128289361842339882
  - Also covered by: [wrong-nebula/forma](https://github.com/wrong-nebula/forma) (github)

- **Closing the Agentic Loop — Kent C. Dodds** (Top pick; agents_mcp_skills; youtube) - Kent C. Dodds details a concrete agent workflow for a 1.5M-line codebase, built on AGENTS.md, architectural decision records, PR contracts and deterministic ship checks you can borrow this week.
  - Link: https://www.youtube.com/watch?v=Zo4hSRXD1Ww

- **claude-ready is a Claude Code skill that audits your repo with one command, /claude-ready, then set…** (Top pick; agents_mcp_skills; x) - It's a Claude Code skill that audits a repo and scaffolds CLAUDE.md, path-scoped rules, permissions and hooks, merging rather than overwriting existing config; early-stage, so review the install scri…
  - Link: https://x.com/RoundtableSpace/status/2128251614007865356

- **Google Cloud's guide to agent design patterns, mapped to Gemini 4. Single agent, sequential, parall…** (Top pick; agents_mcp_skills; x) - Maps ten agent design patterns to Gemini 4 with guidance on when to use each and their cost, useful for choosing an orchestration shape before building, though the source is a secondhand X post rathe…
  - Link: https://x.com/RoundtableSpace/status/2128432807080820810

- **Firecrawl just made its local web crawler 20x faster, and it's free and open source. 100 pages in 5…** (Top pick; dev_tooling; x) - Firecrawl's free, self-hosted crawler is now about 20x faster with 9x less peak memory, and it works with its existing MCP server and SDKs, so agent web-reading gets cheaper to run locally.
  - Link: https://x.com/RoundtableSpace/status/2128460589974364162

- **Flint 1.1 Hands-On: Bug Fixing, SQL Migration and Creative Coding** (Top pick; model_release; youtube) - A hands-on test of Flint 1.1, a mixture-of-experts coding-agent model, covering debugging, SQL migration, and benchmarks, useful for evaluating it as a local or alternative coding model.
  - Link: https://www.youtube.com/watch?v=FNk9gzBKnqo

- **Anthropic has free GitHub repos that most Claude users have never opened. skills: the exact skills …** (Top pick; agents_mcp_skills; x) - Points to Anthropic's official GitHub repos for skills, plugins, and quickstarts that are free to clone and adopt in Claude Code or the Agent SDK this week.
  - Link: https://x.com/RoundtableSpace/status/2128379958787817655

- **Your Claude still starts every chat from zero. These 8 open-source repos give your agent a memory. …** (Top pick; repo_library; x) - Lists eight open-source agent memory projects (claude-mem, mem0, graphiti and others) that could add persistent memory to Claude-based agents, with claude-mem as a quick start.
  - Link: https://x.com/RoundtableSpace/status/2128349759887004033

- **OpenAI and Salesforce expand partnership to bring Salesforce workflows to ChatGPT and dots** (Top pick; industry_business; web) - OpenAI and Salesforce are bringing Salesforce sales, marketing, and revenue-ops workflows into ChatGPT via a plugin, which matters for a Salesforce/Agentforce builder as a possible competing or compl…
  - Link: https://openai.com/index/expanding-our-salesforce-partnership

- **Joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle on…** (Top pick; industry_business; x) - Eight major vendors, including Anthropic and Cloudflare, are backing a NIST post-quantum migration push, which may eventually affect TLS, API auth, and crypto dependencies in your stack.
  - Link: https://x.com/AnthropicAI/status/2128328091781226844

- **8 tech giants that never agree on anything just told the whole internet to change its encryption. A…** (Top pick; industry_business; x) - Eight major vendors, including Anthropic, jointly urged a move to post-quantum encryption "as soon as possible," so cryptographic migration planning may soon affect the APIs and infrastructure you bu…
  - Link: https://x.com/RoundtableSpace/status/2128470556450197740

- **zellige-ai/basinkv** (Top pick; repo_library; github) - It lets you serve long-context LLMs with bounded GPU memory across llama.cpp, SGLang, and vLLM V1, relevant if you self-host models for agent workloads.
  - Link: https://github.com/zellige-ai/basinkv

- **OpenAI's mcpfs** (Notable; agents_mcp_skills; email) - mcpfs exposes MCP servers as a read-only filesystem with tools as shell scripts, so agents and Claude Code can reach MCP resources through plain file access rather than new client integration.
  - Link: https://github.com/openai/mcpfs?utm_source=tldrai

- **Type Errors Cost Our Coding Agents Under 1% of Their Time** (Notable; research; email) - Evil Martians' benchmark finds static typing doesn't speed up coding agents (about 65% solve rates either way, with Sorbet/RBS adding 20-28% overhead in Rails), which challenges the common advice to…
  - Link: https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time?utm_source=tldrdev

- **How to Build a Multi-Agent Orchestrator from Scratch, Part 2** (Notable; agents_mcp_skills; email) - It walks through orchestrating parallel coding agents via headless CLIs, native SDKs, and the Agent Client Protocol, with practical isolation tradeoffs (file locks vs. Git worktrees vs. containerized…
  - Link: https://x.com/ErwinWu000/status/2128133510900883789?utm_source=tldrdev

- **Test-Time Compute Scales Better with Parallel Agent Teams** (Notable; research; email) - Shows that small parallel agent teams sharing results beat solo agents on equal budgets, a concrete pattern you could try in Claude Code or Agent SDK workflows.
  - Link: https://isthatyou.github.io/posts/agent-teams/?utm_source=tldrdev

- **From Filesystems to Databases — Joe Zein, Soal Labs** (Notable; agents_mcp_skills; youtube) - It is a concrete engineering walkthrough of turning messy document archives into a Postgres-backed system of record with scoped MCP tools, relevant to anyone building agent data layers.
  - Link: https://www.youtube.com/watch?v=EQHbmhPT4oY

## 2026-12-03

- **Claude Code v2.1.335** (AI/Claude tooling) - `claude mcp add --web` adds a remote MCP server as a claude.ai connector from the terminal (paid plans); new `Interrupt` hook event (reports whether a person, another session, or the system stopped the turn); tab completion for `/model`, `/effort`, `/mcp` and more; `/access` shows verification programs; `/claude-api harness-audit` finds agent harness code written for older models and proposes fixes.
  - Why it matters: `Interrupt` hooks help unattended agent runs clean up or log stops, and `harness-audit` is a quick way to modernise old agent code after model retirements.
  - Link: https://github.com/anthropics/claude-code/releases

- **CLI-Anything** (GitHub repo) - Generates agent-usable CLIs (JSON output, tests, SKILL.md) for existing software such as GIMP, Blender and LibreOffice via a 7-phase pipeline, plus a CLI-Hub registry; trending today (~588 stars/day, 70.3k total).
  - Why it matters: lets coding agents drive desktop/GUI apps through a stable CLI instead of brittle screen automation; usable from Claude Code, Cursor, Codex.
  - Link: https://github.com/HKUDS/CLI-Anything
  - Safety note: Apache-2.0; last commit date not verified (893 commits on main, news entries through 2026-05-30 seen). Installers write into agent config dirs (~/.claude, ~/.cursor, etc.) and CLI-Hub installs community packages via pip/npm/brew, so review scripts first; past fixes for path-injection/traversal issues were noted. Vetted via repo page only (API access unavailable).

## 2026-12-02

- **Claude Managed Agents on Amazon Bedrock (beta)** (AI/Claude tooling) - Claude Managed Agents launched in beta on Bedrock (Dec 1), with AWS operating the service, billing usage and controlling access via IAM.
  - Why it matters: lets teams already on AWS run server-hosted Claude agents under existing IAM/billing instead of wiring their own agent loop and sandbox.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude API changes: Sonnet 4.5 retired, Opus 4.8 fast mode removed** (AI/Claude tooling) - Nov 30 release note: Sonnet 4.5 retired on the API and fast mode removed for Opus 4.8; Opus 4.5 retirement is scheduled for Jan 22, 2027.
  - Why it matters: any code pinning `claude-sonnet-4-5` will fail; migrate model IDs and drop fast-mode params for Opus 4.8.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Code v2.1.333 / v2.1.334** (AI/Claude tooling) - REVIEW.md support for `/code-review` (folder-level in 2.1.334), stopping a single workflow agent while others continue, hang caps (30s/60s) on slow `git status`/token counts, and a cap of 8 consecutive `asyncRewake` hook wakes.
  - Why it matters: you can steer automated reviews per directory and avoid runaway hook loops in unattended agent runs.
  - Link: https://github.com/anthropics/claude-code/releases

- **clara** (GitHub repo) - Project management for teams using coding agents: the board is Markdown files in your repo, with a CLI/web board for people and MCP for agents.
  - Why it matters: gives agents and humans one shared, version-controlled task board with no server or account.
  - Link: https://github.com/sherwinvishesh/clara
  - Safety note: Apache-2.0; ~678 stars, 813 commits, active; npm package is `clara-ipm` (README warns `clara` is a different package). Source not audited; review before trusting repo commands.

- **fast-anything** (GitHub repo) - Profiles an app, has your coding agent port only the hot functions to Rust, and replays recorded calls to verify identical behavior before swapping in.
  - Why it matters: a verification-gated approach to agent-driven optimization across Python/JS/Go/Java and more; ships as Claude Code plugin and MCP server.
  - Link: https://github.com/EL4CTEO/fast-anything
  - Safety note: Apache-2.0 or MIT; ~5.4k stars, 275 commits, pushed Dec 1; created Nov 21 so young, benchmarks are self-reported; no obfuscation seen on README.

- **safe-anything** (GitHub repo) - Rust security scanner for code, secrets, IaC and lockfiles (via OSV.dev), also reviewing MCP/Claude Code configs; CLI, MCP server, Claude Code plugin, GitHub Action.
  - Why it matters: cheap pre-merge gate for agent-written code and for auditing your agent setup.
  - Link: https://github.com/erkamyaman/safe-anything
  - Safety note: MIT; ~966 stars, 173 commits, active; created Nov 22 (young). Only network call is OSV.dev (`--offline` disables). README rule counts are slightly inconsistent; pin versions.

## 2026-12-02 (AKD)

- **anthropics/anthropic-sdk-python v2.16.0** (Top pick; dev_tooling; github) - The Python SDK's bash tool now kills child processes on timeout, changes output truncation and timeout limits, and requires `BashSession.start()` instead of the bare constructor, so check existing ag…
  - Link: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.16.0

- **[AINews] Amazon Ergo 1.1T-A55B: new US Open Weights Leader... beating Thinky?** (Top pick; model_release; web) - Amazon's open-weights Ergo (1.1T total, 55B active, 1M context) is the top US open model on Artificial Analysis, though it uses far more tokens per task and Bedrock pricing runs $1/$3 per million tok…
  - Link: https://latent.space/p/ainews-amazon-ergo-1-1t-a55b-new-us-open-weights-leader-beating-thinky/
  - Also covered by: [Amazon just released its first open-weight AI model, and it's aimed straight at coding agents. → Er…](https://x.com/RoundtableSpace/status/2127987372294131830) (x)
  - Also covered by: [Amazon Ergo: Open Weights Model on Trainium, Tested Hands-on](https://www.youtube.com/watch?v=QG91JoQEs4g) (youtube)

- **anthropics/claude-code v2.1.334** (Top pick; dev_tooling; github) - Adds a `/model` search box, new `modelPricing` cache-write keys (old keys still work), and a fix for thinking-disabled requests on models that reject it, so check any custom pricing or gateway config…
  - Link: https://github.com/anthropics/claude-code/releases/tag/v2.1.334

- **How Gemini 4 Put Google DeepMind Back at the Frontier — Melvin Johnson & Omar Sanseviero** (Top pick; model_release; web) - Covers how Gemini 4 is post-trained for multi-day engineering agents, including grading patches on mergeability and the Antigravity usage data behind it, useful for judging which Gemini model to use…
  - Link: https://latent.space/p/how_gemini_4_put_google_deepmind_back_at_the_frontier_melvin_johnson_omar_sanseviero/

- **Safari ships a built-in MCP server for AI coding agents** (Top pick; agents_mcp_skills; email) - Safari 27's built-in MCP server in safaridriver gives Claude Code and similar agents native browser control with no extra install, a low-friction alternative to Playwright MCP or Chrome DevTools MCP.
  - Link: https://flaviocopes.com/safari-mcp/?utm_source=tldrnewsletter

- **n8n built an open-source AI agent with its own computer, and it handles the errands you keep puttin…** (Top pick; agents_mcp_skills; x) - Open-source (Apache-2.0) agent that runs locally with any major model and asks before sending or spending, relevant to agent sandboxing and safety; the 98% and 0-unsafe-action figures are self-report…
  - Link: https://x.com/RoundtableSpace/status/2128002471679447099

- **Codex Cloud Updates** (Top pick; dev_tooling; youtube) - Codex Cloud can now drive a browser and desktop to build, test, and reproduce bugs, with SSH and preview-link access for hands-on trials.
  - Link: https://www.youtube.com/watch?v=LmvFi7__9fc

- **How agents are reshaping software engineering** (Top pick; agents_mcp_skills; email) - Google's Antigravity Orchestrator hands planning, implementation, and testing across models within one task, reporting near-parity on Terminal-Bench 4.0 with 19% faster runs, relevant to your agentic…
  - Link: https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/?utm_source=tldrdev

- **Mistral Multimodal Embed** (Top pick; model_release; email) - Open-weight 1.2B model embedding text, images, and video in one shared space, a practical option for multimodal search or classification you could self-host.
  - Link: https://mistral.ai/news/mistral-multimodal-embed/?utm_source=tldrai
  - Also covered by: [Clipstral from Mistral: Search Images and Videos Locally in 10 Languages](https://www.youtube.com/watch?v=9ItesPWfzkk) (youtube)

- **Claude is coming to companies' own data centers for the first time. → AWS installs and runs the har…** (Top pick; industry_business; x) - Claude may soon run on-premises in customers' own data centers via AWS AI Factories, with Nitro v7 isolation, opening regulated-industry use, though it isn't generally available yet.
  - Link: https://x.com/RoundtableSpace/status/2128010021434802430

- **Project C2: AWS technique finds bugs advanced models miss** (Top pick; dev_tooling; email) - AWS's Project Code Confidence pairs LLMs with automated reasoning to catch subtle bugs that frontier models miss, with 800 found across 22 open-source projects and access planned for select customers.
  - Link: https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss?utm_source=tldrai

- **adf (agent desktop fleet) gives AI agents their own sandboxed Linux desktops on your own computer, …** (Top pick; agents_mcp_skills; x) - Gives Claude Code and other MCP clients sandboxed Linux desktops in ~1s microVMs for computer-use tasks, Apache-2.0, but early stage with a script installer to review first.
  - Link: https://x.com/RoundtableSpace/status/2127957173133025366

- **Ratchet turns the rules in your CLAUDE.md or AGENTS.md into checks that block forbidden commands be…** (Top pick; agents_mcp_skills; x) - Ratchet compiles CLAUDE.md/AGENTS.md rules into deterministic pre-execution checks that block forbidden commands, a concrete, MIT-licensed guardrail for Claude Code workflows.
  - Link: https://x.com/RoundtableSpace/status/2127949623943647656

- **make-the-film is a 57-line Agent Skill that lets a coding agent make a short film from one or two p…** (Top pick; agents_mcp_skills; x) - A 57-line Apache-2.0 Agent Skill that has the coding agent write its own renderers and audio, with no video models, Blender, or Remotion, installable now via `npx skills add` and usable from Claude C…
  - Link: https://x.com/RoundtableSpace/status/2127972272761938002

- **The New Job of the Data Team Is Providing Context to AI — George Fraser, Fivetran** (Top pick; agents_mcp_skills; youtube) - Explains why MCP-direct access to scattered systems falls short for analytics and proposes an AGENTS schema plus dbt models as the context layer, which is a concrete pattern to try with your Salesfor…
  - Link: https://www.youtube.com/watch?v=sMkeP2FQWbc

- **CLI-Anything just hit #1 Repository of the Day on GitHub Trending, and the idea behind it is simple…** (Top pick; repo_library; x) - CLI-Anything wraps arbitrary software in agent-usable CLIs, and its one-line pip install through CLI-Hub could give your Claude Code agents a shell path into apps that lack APIs.
  - Link: https://x.com/RoundtableSpace/status/2127874126534648078

- **Stanford's CS329Z, "Engineering AI Agents", has its lecture slides and videos online. It covers RAG…** (Top pick; agents_mcp_skills; x) - Stanford's free lecture series on building agents covers RAG, tool use, MCP, DSPy and agent loops, a structured way to learn the stack you already use.
  - Link: https://x.com/RoundtableSpace/status/2127919424263143898

- **criptogus/juridico-open** (Top pick; repo_library; github) - Open-source Brazilian legal texts packaged as verifiable-source skills for agents, which fits the agent-skills interest but has little overlap with this reader's stack or Salesforce work.
  - Link: https://github.com/criptogus/juridico-open

- **Stop paying for OpusClip. AutoClip does it for free on your own computer. → Drop in a link, a video…** (Top pick; repo_library; x) - A free, MIT-licensed, self-hosted alternative to OpusClip that runs offline via Ollama and Whisper, relevant if you build local AI video tooling.
  - Link: https://x.com/RoundtableSpace/status/2128040221144941048

- **xuliang2024/wechat-notify-agent** (Top pick; repo_library; github) - It gives agents a self-hosted HTTP endpoint to push notifications to personal WeChat, an open-source alternative to Server酱/PushPlus that a Claude Code or Agent SDK workflow could call directly.
  - Link: https://github.com/xuliang2024/wechat-notify-agent

- **Inside GitHub Copilot Code Review** (Notable; dev_tooling; email) - Copilot code review now runs several independent reviewers on different models and merges their findings, a reusable pattern for multi-model agent review workflows.
  - Link: https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/?utm_source=tldrai

- **Anthropic delays next model training over safety concerns** (Notable; model_release; email) - Anthropic's next model training is reportedly slipping from November to January while it fixes security issues and swaps third-party dependencies, so expect a later release and watch for related safe…
  - Link: https://arstechnica.com/ai/2026/11/anthropic-delays-ai-model-training-to-address-safety-self-improvement-concerns/?utm_source=tldrnewsletter

- **OpenRouter spending shifts toward Google** (Notable; industry_business; email) - OpenRouter spend shifted to Google models for the first time in 2026, and Gemini Neon 4 is now available there, which matters if you route Claude-adjacent workloads through OpenRouter and want to ben…
  - Link: https://x.com/OpenRouter/status/2127441848339988867?utm_source=tldrai

- **Olmicro: Efficient Hybrid Models** (Notable; model_release; email) - Olmicro is a fully open small hybrid model family, so it's a candidate for running locally or fine-tuning on modest hardware without API dependence.
  - Link: https://allenai.org/blog/olmicro?utm_source=tldrai

- **Claude Code Code Mode: Does It Actually Save Tokens?** (Notable; dev_tooling; youtube) - Tests Claude Code's experimental Code Mode across 18 sessions on Opus 5.5 to see whether it cuts tokens (about -64% on one job) or backfires on others.
  - Link: https://www.youtube.com/watch?v=ra0TUzEtWDY

## 2026-12-01 (AKD)
## 2026-12-01

Quiet feed: nothing new in the last 48h beyond what the AKD entry below already lists, so these are Claude Code releases from the last week. No repos included: GitHub access to third-party repos was blocked this session, so none could be vetted.

- **Claude Code 2.1.332: skills from MCP servers (beta) + PreSkillShellCommand hook** (AI/Claude tooling) - MCP servers can now ship skills that show up in the `/` menu as `server:skill`, and a new hook event can refuse a skill's inline shell commands as it loads.
  - Why it matters: lets you distribute reusable agent workflows via an MCP server, and gate third-party skills that run shell commands. The same release maps `sonnet` to Sonnet 5.5 on Google Cloud's Agent Platform and Microsoft Foundry, and makes `--model default` fall back to an older model instead of erroring.
  - Link: https://code.claude.com/docs/en/changelog.md

- **Claude Code 2.1.331: Code Mode on Bedrock/Agent Platform/Foundry/Claude Platform on AWS, plugin `optionalDependencies`** (AI/Claude tooling) - Code Mode now works in terminal sessions on the third-party providers, plugin manifests support `optionalDependencies`, and `claude doctor` reports API connectivity.
  - Why it matters: enterprise setups on cloud providers get the same token-saving Code Mode, and plugin authors can split optional pieces into separately removable plugins. Note: managed plugin marketplaces in `extraKnownMarketplaces` auto-update by default on or after Nov 30; set `"autoUpdate": false` to opt out.
  - Link: https://code.claude.com/docs/en/changelog.md

## 2026-11-24 (AKD)

- **NVIDIA Nemotron-Labs-Image 30B** (Top pick; model_release; email) - Open-weight 30B image model with only 3B active parameters per step, so it may be runnable locally via ComfyUI-style tooling without heavy GPU rental.
  - Link: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B?utm_source=tldrai

- **anthropics/claude-code v2.1.333** (Top pick; dev_tooling; github) - Claude Code v2.1.333 adds REVIEW.md support to /code-review, per-agent stop in workflows, and plugin validation that lists the commands and servers a plugin runs, useful for auditing third-party plug…
  - Link: https://github.com/anthropics/claude-code/releases/tag/v2.1.333

- **anthropics/anthropic-sdk-python v2.15.0** (Top pick; dev_tooling; github) - Removes retired Claude Sonnet 4.5 model IDs from the SDK, so any code still pinned to them will fail and needs migrating to a current model.
  - Link: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.15.0

- **Auto Ontology** (Top pick; repo_library; email) - An open NVIDIA library that auto-generates business context from enterprise metadata and serves it to agents via MCP, relevant to text-to-SQL and Salesforce-style data agents.
  - Link: https://github.com/NVIDIA/auto-ontology?utm_source=tldrai

- **Gemini Neon + Code Mode: 95% Fewer Tokens** (Top pick; dev_tooling; youtube) - Shows how Gemini tool retrieval plus code mode cut one agent's input tokens about 95% (564k to 30k) on the same task, with a demo repo to test against.
  - Link: https://www.youtube.com/watch?v=mvqsiQk5iqQ

- **You can now run the Claude Security plugin for Claude Code as a GitHub Action. It reviews your pull…** (Top pick; agents_mcp_skills; x) - Runs the Claude Security plugin as a GitHub Action that reviews PRs, suggests committable fixes, and can block merges, a directly adoptable CI security step.
  - Link: https://x.com/ClaudeDevs/status/2127487260300079139

- **We've just expanded the Claude Code Projects public beta to Team and Enterprise. To get started, an…** (Top pick; dev_tooling; x) - Claude Code Projects public beta now reaches Team and Enterprise plans, but an org Owner must enable "Project coordinator" in Organization settings first.
  - Link: https://x.com/ClaudeDevs/status/2127508383783903626
  - Also covered by: [Anthropic just opened Claude Code Projects to Team and Enterprise: one conversation where Claude sp…](https://x.com/RoundtableSpace/status/2127557036561084586) (x)

- **Sophon-Realtime v1** (Top pick; model_release; email) - An open full-duplex voice model that listens while speaking and runs locally on a 24 GB GPU or 16 GB Mac, relevant if you build voice agents.
  - Link: https://github.com/adventists-ai/sophon-realtime?utm_source=tldrai

- **How Canva Competes in the AI Era: Models, Evals & MCP** (Top pick; model_release; web) - Canva released its Craft image model and is exposing its AI products to assistants via MCP, which is relevant if you build MCP integrations for design workflows.
  - Link: https://latent.space/p/canva/

- **Scaling Enterprise AI: Platform Challenges Beyond MCP — Utkarsh Shrivastava, Netflix** (Top pick; agents_mcp_skills; youtube) - Relevant to an FDE building enterprise agents: it argues MCP connections alone don't resolve conflicting data sources, and details Netflix's access controls, regression evals, and CI for agent rollou…
  - Link: https://www.youtube.com/watch?v=CPFzXqnxIfk

- **Captae is a free local media downloader and library with an MCP server, so Claude and Cursor can do…** (Top pick; agents_mcp_skills; x) - It adds an MCP server to a local, AGPL-licensed media downloader and transcriber, so Claude Code could drive yt-dlp downloads and faster-whisper transcription on your machine.
  - Link: https://x.com/RoundtableSpace/status/2127587236200034393

- **Vercel eve 1.6** (Top pick; agents_mcp_skills; email) - Vercel's eve 1.6 lets evals grade a single next turn from a fixed history and adds distinct turn-versus-session error types, useful for testing agents built on the Vercel framework.
  - Link: https://github.com/vercel/eve?utm_source=tldrdev

- **mocasus/unprompted** (Top pick; repo_library; github) - A drop-in skill and automated UI linter that steers AI coding agents away from generic-looking web design, directly useful for Tailwind/React output from Claude Code.
  - Link: https://github.com/mocasus/unprompted

- **agent-sim lets AI agents test iOS apps on an ordinary Linux machine: no Mac, no GPU. They tap, type…** (Top pick; agents_mcp_skills; x) - agent-sim is an Apache-2.0 MCP server that lets agents drive and test iOS apps from Linux with no Mac or GPU, which is directly useful for agentic test workflows, though it is early.
  - Link: https://x.com/RoundtableSpace/status/2127602337493434871

- **zoefix/claude-manager** (Top pick; repo_library; github) - Runs multiple Claude accounts on one machine via per-account sandboxes with isolated fingerprints, network egress, and file folders, which may be relevant to agent sandboxing but also raises account-…
  - Link: https://github.com/zoefix/claude-manager

- **DoorDash reduced LLM search costs by 98% without losing accuracy** (Top pick; industry_business; web) - DoorDash reports a 98% cut in LLM search costs without accuracy loss, which is a concrete cost-reduction pattern worth checking against your own retrieval and API spend.
  - Link: https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/

- **agy-fast is a plugin for Google Antigravity that batches many small agent actions into single local…** (Top pick; agents_mcp_skills; x) - agy-fast batches agent tool calls into single local calls, claiming 34% fewer LLM turns, but those benchmarks are unverified and it installs via a script, so review it first.
  - Link: https://x.com/RoundtableSpace/status/2127572135979979145

- **gaborhood/ldsr-portable** (Top pick; repo_library; github) - Relevant to the image/video tooling side: a portable Windows CUDA 12.8 runner with FP8 and GGUF support, though it's a niche local inference workspace rather than an agent or coding tool.
  - Link: https://github.com/gaborhood/ldsr-portable

- **Today, we released a set of theoretical papers on lattice cryptography—a method of protecting data …** (Top pick; research; x) - Anthropic's theoretical lattice-crypto result is asymptotic and impractical at real key sizes, so no action is needed for ML-KEM/ML-DSA deployments, but it lowers long-term confidence in structured l…
  - Link: https://x.com/AnthropicAI/status/2127538548119339339

- **d1.3-ultra decision model** (Notable; model_release; email) - A new decision-focused model from Liquid AI that extracts data from documents and audio, which could be worth testing against your agent or extraction workflows if you already use Liquid's console.
  - Link: https://x.com/liquidai/status/2126374995399975380?utm_source=tldrai

- **Nemotron 3.5 Parse: Hands-On Local Test of NVIDIA's Document Parser** (Notable; model_release; youtube) - A local hands-on test of NVIDIA's Nemotron 3.5 Parse document-to-structured-data model, useful if you're evaluating OCR or table extraction for agent pipelines.
  - Link: https://www.youtube.com/watch?v=JsYmJ5KdL50

- **Groundhog-1 Tested: A MoE Decision Model with Vision Locally** (Notable; model_release; youtube) - A hands-on local test of Groundhog-1, a 26B mixture-of-experts model with vision, useful if you want a self-hosted option for decision-making agents.
  - Link: https://www.youtube.com/watch?v=4wPFcDb2Jyw

- **How Hive made its GraphQL schema explorer 200x faster** (Notable; dev_tooling; email) - Relevant to a GraphQL/TypeScript builder: it shows a concrete pattern (precomputed binary schema snapshots instead of per-request parsing) that could cut latency and memory in schema-heavy tooling.
  - Link: https://the-guild.dev/graphql/hive/blog/hive-console-schema-explorer-binary-snapshots?utm_source=tldrdev

## 2026-11-30

- **Claude Code 2.1.332: MCP-served skills + PreSkillShellCommand hook** (AI/Claude tooling) - MCP servers can now ship skills (beta, shown as `server:skill`), and a new hook can refuse a skill's inline shell commands as it loads.
  - Why it matters: lets you distribute reusable agent workflows via an MCP server, and gives you a guardrail against untrusted skills running shell commands.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.327-2.1.331: smaller workflow wins** (AI/Claude tooling) - `claude mcp add-json <name> -` reads server JSON from stdin (keeps tokens off the command line); `"onFailure": "block"` for `mcp_tool` hooks; `/loop` and scheduled tasks can run up to 30 days (was 7); `/status` flags broken skills/hooks/keybindings; `/code-review` tags findings Important/Pre-existing/Nit.
  - Why it matters: safer MCP credential handling and longer-lived scheduled agent routines.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Platform: Message threads, linked billing, self-hosted Managed Agents (betas)** (AI/Claude tooling) - Nov 2: server-kept conversation state so requests send only new messages; Nov 17: `billing_policy` lets customers pay for usage through their own Claude org; Nov 12: run the Managed Agents service on your own infrastructure (via account team).
  - Why it matters: less token/payload overhead for long chats, and a billing model for apps built on Claude.
  - Link: https://platform.claude.com/docs/en/release-notes/overview

- **Claude Fable 5.2 / Mythos 5.2 and deprecations** (AI/Claude tooling) - Launched Nov 9 with 1M context, 128k output; Fable 5.2 is $8/$40 per MTok, fast mode via `speed: "fast"`. Mythos 5.2 is limited to verified orgs. Opus 4.8 fast mode is removed today (Nov 30) with no fallback; `claude-opus-4-5` retires Jan 22, 2027; `computer_20251124` now returns 400 on most platforms.
  - Why it matters: check your code for removed fast mode and retiring model IDs.
  - Link: https://platform.claude.com/docs/en/release-notes/overview

Repos: none included. Searches surfaced several fast-rising new repos, but I could not vouch for their star/contributor history, so I skipped them.

## 2026-11-29 (AKD)

- **Claude Code Security: Is Your Settings File the Way In?** (Top pick; agents_mcp_skills; youtube) - Shows how attackers abuse Claude Code settings files and leaked transcripts, and names two free audit skills, so it's worth checking your /hooks, /mcp, and /skills config today.
  - Link: https://www.youtube.com/watch?v=gjOl20e2ZZ4

- **Clipping tools like OpusClip charge monthly and process your videos in the cloud. AutoClip is a fre…** (Top pick; repo_library; x) - A free, MIT-licensed, local video clipper with an MCP server that Claude Code can call directly, a useful alternative to cloud tools like OpusClip if you want agent-driven clip generation.
  - Link: https://x.com/RoundtableSpace/status/2126892659595780336

- **shifulegend/claude-ready** (Top pick; agents_mcp_skills; github) - A ready-made Claude Code skill that audits a repo and scaffolds CLAUDE.md, scoped rules, permissions, and hooks, so you can adopt the setup in one command.
  - Link: https://github.com/shifulegend/claude-ready

- **tornikeo/declaude** (Top pick; agents_mcp_skills; github) - A read-only forensic scanner and skill that audits Claude Code configs for silent overrides, planted rules, and secret leaks, which is directly useful for hardening agent setups; note it recommends r…
  - Link: https://github.com/tornikeo/declaude

- **itsthecsguy/ratchet** (Top pick; repo_library; github) - Ratchet turns CLAUDE.md, AGENTS.md, and SKILL.md guardrails into deterministic, checkable rules, which is directly useful for enforcing consistent behavior in Claude Code and other agent harnesses.
  - Link: https://github.com/itsthecsguy/ratchet

- **You can now turn Claude Code into a game studio. OpenGame is an open-source game agent that works w…** (Top pick; repo_library; x) - Adds an open-source game-generation agent that runs on Claude Code and 20+ other coding agents, with templates, asset generation, and headless playtesting, a possible fit for your agent-workflow and…
  - Link: https://x.com/RoundtableSpace/status/2126998355305693349

- **Gemini 4 Neon is one of the strongest models right now, but most people don't know how to get the m…** (Top pick; model_release; x) - A Gemini model paired with Antigravity, Google's agent app, shares workflow tips (/swarm, /grill-me, remote control), but the "best model" claim is an opinion, not established.
  - Link: https://x.com/RoundtableSpace/status/2126907759064977846

- **Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley** (Top pick; agents_mcp_skills; youtube) - Shows how to add ontology-based validation before and after agent tool calls, including Claude Code hooks, so a valid-looking call that breaks domain rules gets caught.
  - Link: https://www.youtube.com/watch?v=438fSpJ-FjE

- **SAVE THIS: 5 GitHub repos worth trying this week. 1. KuroCat: a tiny desktop cat that types along w…** (Top pick; repo_library; x) - Several listed repos are adoptable this week, notably gguf-radar for scanning model files for malware and shrink-anything for pruning dead code while keeping tests green.
  - Link: https://x.com/RoundtableSpace/status/2127028554252926980
  - Also covered by: [KuroCat is a free desktop cat that types along with you. It closes its eyes when you enter a passwo…](https://x.com/RoundtableSpace/status/2127036103756812688) (x)

## 2026-11-29

- **Claude Code 2.1.332: skills from MCP servers (beta) + `PreSkillShellCommand` hook** (AI/Claude tooling) - MCP servers can now ship skills, shown as `server:skill` in the `/` menu; a new hook can refuse a skill's inline shell commands as it loads.
  - Why it matters: lets you distribute reusable agent workflows via an MCP server, and gives a guardrail for vetting third-party skills before they run shell code.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.328-2.1.331: hooks, Code Mode, cloud-provider parity** (AI/Claude tooling) - `"onFailure": "block"` for `mcp_tool` hooks; Code Mode in terminal sessions on Bedrock, Google Cloud, Foundry and Claude Platform on AWS; auto mode for Opus 4.6/Sonnet 4.6 on those providers; `optionalDependencies` in plugin manifests; `/tasks` lists scheduled tasks and `/loop` wakeups.
  - Why it matters: hooks can now fail closed on MCP tool errors, and enterprise cloud setups get the same agent features as the first-party API.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.330: `easel` built-in mod for charts** (AI/Claude tooling) - a built-in mod that draws charts (macOS and Linux), plus `/fork` in VS Code.
  - Why it matters: quick in-session visualization of data without writing plotting code.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude API: linked billing (beta), self-hosted Managed Agents** (AI/Claude tooling) - Nov 17: `billing_policy` on `/v1/messages` lets customers link their own Claude org and pay for usage via your app (header `user-profiles-billing-2026-10-01`). Nov 12: the whole Managed Agents service can run on your own infrastructure (via your Anthropic account team).
  - Why it matters: relevant if you build an app on Claude and want users to bring their own billing, or need agents/session history to stay in your own environment.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Deprecations to plan for** (AI/Claude tooling) - `claude-opus-4-5` retires on the Claude API on 2027-01-22 (migrate to Opus 5.5); Claude Code fast mode for Opus 4.8 is removed 2026-11-30.
  - Why it matters: check pinned model IDs in your projects now.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **HKUDS/CLI-Anything** (GitHub repo) - generates command-line interfaces for existing software (GIMP, Blender, LibreOffice) so agents can drive it, plus CLI-Hub, a package manager for those CLIs. Trending on GitHub today.
  - Why it matters: an alternative to bespoke MCP servers when you want an agent to operate desktop software via a shell.
  - Link: https://github.com/HKUDS/CLI-Anything
  - Safety note: Apache-2.0, ~68k stars, 893 commits. I could not confirm the last-commit date or contributor count. Install paths run shell scripts that write to agent config dirs (`~/.cursor`, `~/.codex`, etc.) and `npx skills add -g -y` skips prompts; Hub CLIs are third-party. Read the scripts before running.

- **jingyaogong/minimind** (GitHub repo) - trains a ~64M-parameter LLM from scratch in about 2 hours on one 3090; covers pretraining, SFT, LoRA, DPO, RL (PPO/GRPO/CISPO), tool use and distillation, with an OpenAI-compatible server.
  - Why it matters: a readable end-to-end reference for learning or prototyping small-model training and RL pipelines.
  - Link: https://github.com/jingyaogong/minimind
  - Safety note: Apache-2.0, ~73k stars, 457 commits. Last-commit date and contributor count not confirmed.

## 2026-11-28 (AKD)

- **Google engineers have open-sourced most of what you need to turn a coding agent into a full enginee…** (Top pick; agents_mcp_skills; x) - Relevant for agent builders: it bundles several open-source Google agent tools (gemini-cli, adk-python, A2A, chrome-devtools-mcp), and the post's suggested starting trio is a concrete first step wort…
  - Link: https://x.com/RoundtableSpace/status/2126620868013109740

- **NVIDIA just open-sourced a fix for AI agents giving wrong answers about your company's data. Ask an…** (Top pick; agents_mcp_skills; x) - Open-source NVIDIA Auto Ontology exposes database semantics via MCP so agents verify business terms like "revenue" before writing SQL, a concrete fix for wrong-number answers.
  - Link: https://x.com/RoundtableSpace/status/2126560470027092005

- **GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims** (Top pick; other; web) - Malicious GGUF models on Hugging Face reached about 2,400 victims, so vet model files before loading them into local inference or agent tooling.
  - Link: https://malspark.com/blog/malicious-gguf-models-hugging-face/

- **Your LLM Judge Is Hallucinating Too — Brian Kennedy, ZoomInfo** (Top pick; agents_mcp_skills; youtube) - Shows that a single LLM judge can approve failed agent actions, and that splitting evaluation into seven yes-or-no checks caught twice as many failures at 40x lower cost.
  - Link: https://www.youtube.com/watch?v=DQwcuXgAIA0

- **xAI's own Grok toolkit is free on GitHub. Add these tools and your Grok Bot works like a dev team: …** (Top pick; agents_mcp_skills; x) - Lists xAI's official Grok Build coding agent, SDKs, and a grok-build plugin for Claude Code, so it's adoptable this week, though the post is a curated roundup rather than a primary announcement.
  - Link: https://x.com/RoundtableSpace/status/2126492522684059739

- **Google released an experimental deep research skill that turns your coding agent into a proper rese…** (Top pick; agents_mcp_skills; x) - A 16-line experimental Google deep-research skill for coding agents, installable via `npx skills add`, that adds parallel subagent research to a Claude-style workflow with minor tweaks.
  - Link: https://x.com/RoundtableSpace/status/2126673716956553317

- **Samsung's 0.1-Bit LLM: What Did It Lose?** (Top pick; research; youtube) - Samsung's LittleBit-2 compresses Llama 2 13B to about 0.8 GB via sub-1-bit weights, a research result with no mature tooling yet, though a model release is pending.
  - Link: https://www.youtube.com/watch?v=Sur7FfmvDos

- **Nvidia chip buyers told to rule out Chinese renters** (Top pick; industry_business; email) - A new US rule bars Chinese firms from renting Nvidia GPUs in overseas data centers, which could affect GPU availability and cloud pricing for your builds and deployments.
  - Link: https://www.cnbc.com/2026/11/26/neoclouds-nvidia-china-ai.html?utm_source=tldrnewsletter

- **lumtekvn/lumreels** (Top pick; repo_library; github) - This is a new open-source MCP/CLI/REST tool that generates 9:16 vertical videos by having AI write HTML/SVG/WebGL per scene, which fits the reader's AI video tooling and MCP interests, with a clear f…
  - Link: https://github.com/lumtekvn/lumreels
  - Also covered by: [Someone just open-sourced GitHub for videos edited by AI agents. It's called v2. → Every version of…](https://x.com/RoundtableSpace/status/2126681266955399602) (x)

- **LayerStream: faster MoE fine-tuning on fewer or cheaper GPUs** (Top pick; dev_tooling; email) - LayerStream streams per-layer state through the GPU from host memory, cutting MoE fine-tuning time 3x and GPU cost per token 68%, though the numbers are vendor-reported.
  - Link: https://nebius.com/blog/posts/layerstream-moe-fine-tuning?utm_source=tldrai

- **sol1560/Captae** (Top pick; repo_library; github) - It exposes an MCP server for AI assistants on top of a local media downloader, which is relevant if you build MCP tooling, though its value depends on how well the server is scoped and secured.
  - Link: https://github.com/sol1560/Captae

- **CodeGeek04/agent-desktop-fleet** (Top pick; agents_mcp_skills; github) - Runs many sandboxed Linux desktops as microVMs with MCP tools, directly relevant to agent sandboxing and safely giving Claude Code-style agents computer-use access locally.
  - Link: https://github.com/CodeGeek04/agent-desktop-fleet

- **MathewJames044/ai-api-proxy** (Top pick; repo_library; github) - A unified proxy that routes requests across multiple AI model APIs behind one endpoint, useful if you swap models or need failover without touching client code.
  - Link: https://github.com/MathewJames044/ai-api-proxy

- **Set up a self-optimizing `slow-turn-retro` Stop hook for my coding agents so that whenever an inter…** (Top pick; agents_mcp_skills; x) - A Stop hook for Claude Code and similar agents that detects turns over 10 minutes and proposes safe speedups, directly relevant to agent workflow tuning.
  - Link: https://x.com/RoundtableSpace/status/2126484973355987320

- **Your coding agent can make animations and videos now. These are the open-source repos to give it: →…** (Top pick; repo_library; x) - It lists the Remotion skills package for Claude Code, which the reader already uses in their stack, plus other open-source animation tools that could be wired into an agent workflow within a week.
  - Link: https://x.com/RoundtableSpace/status/2126651067177861454

- **Plato's Key** (Top pick; research; email) - Separately trained models share geometrically similar internal representations that a simple closed-form rotation-and-scale map can translate between, which could enable cheap model interop or swappi…
  - Link: https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key?utm_source=tldrai

- **Claude Code sabotage: preliminary benchmarking** (Top pick; research; web) - A preliminary benchmark studying whether Claude Code can sabotage tasks it is given, relevant to anyone running it in autonomous or agentic workflows.
  - Link: https://xinyadu.github.io/blog/claude-code-sabotage.html

- **Looped Transformers: Thinking twice with the same weights** (Top pick; research; email) - Running some transformer layers multiple times per token adds compute without adding weights, which could change how you think about model capacity versus cost.
  - Link: https://huggingface.co/spaces/dlouapre/looped-transformers?utm_source=tldrdev

- **Context Rot Is Mostly Solved. Except This One** (Notable; research; youtube) - Covers five named context-failure modes (poisoning, distraction, confusion, clash, self-conditioning) for long-running coding agents, with fixes, directly applicable to Claude Code and Agent SDK work…
  - Link: https://www.youtube.com/watch?v=N3lMEjynpr8

- **Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday** (Notable; model_release; youtube) - Shows a concrete production pattern for using Jev as a fast System One model for UI action autocomplete and in-database SQL filtering, directly relevant to your TypeSafe/Jev work.
  - Link: https://www.youtube.com/watch?v=5hhlNHRVxB4

- **Hy-MT3: I Tested 102 Languages Locally with llama.cpp** (Notable; model_release; youtube) - A local, open-weight 30B multilingual translation model (GGUF) runnable through llama.cpp, so it's adoptable this week for offline translation or as a self-hosted MT step in pipelines.
  - Link: https://www.youtube.com/watch?v=wNXzLh6LVDM

## 2026-11-28

- **Claude Code 2.1.332** (AI/Claude tooling) - Adds beta skills served from MCP servers (shown as `server:skill` in the `/` menu) and a `PreSkillShellCommand` hook that can refuse a skill's inline shell commands.
  - Why it matters: MCP servers can now ship reusable skills, and hooks can gate skill shell execution, which helps when you hand agents third-party skills.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.330 / 2.1.331** (AI/Claude tooling) - Recurring tasks and `/loop` now run up to 30 days (was 7). Code Mode in terminal sessions is now available on Bedrock, Google Cloud's Agent Platform, Foundry and Claude Platform on AWS. Plugin manifests support `optionalDependencies`.
  - Why it matters: Scheduled routines last a month. Saved tasks from before 2.1.329 mostly need to be re-scheduled.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Fable 5.2 and Mythos 5.2** (AI/Claude tooling) - Announced Nov 9 as Anthropic's most capable models for demanding technical work. This is a few days older than the 48-hour window, but I couldn't find any newer model news. I only saw the headline on the news page, not the full announcement, so I'm not repeating third-party claims about speed or price. Check the announcement for details.
  - Why it matters: These are the newest Claude models to evaluate for hard coding and agent tasks.
  - Link: https://www.anthropic.com/news

Repos: none vetted today. Trending-roundup sites were unreachable or unverifiable. `anthropics/skills` is trending, but I couldn't confirm its repo-level license or last commit date, so I skipped it.

## 2026-11-27 (AKD)

- **modelcontextprotocol/servers v2.6.0** (Top pick; agents_mcp_skills; github) - Security release fixing eight vulnerabilities across mcp-server-git, server-memory, server-fetch and (on Windows) server-filesystem; upgrade these packages now.
  - Link: https://github.com/modelcontextprotocol/servers/releases/tag/v2.6.0

- **Vite 8.4 is out!** (Top pick; dev_tooling; email) - Vite 8.4 adds an opt-in dev server allowlist and a few CSS/import fixes, relevant to your React/Vite/Vercel stack; test before enabling the allowlist.
  - Link: https://vite.dev/blog/announcing-vite8-4?utm_source=tldrdev

- **Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare** (Top pick; model_release; youtube) - Cloudflare's Workers AI team demos its own System 1 decision models (Clef, Cleric) on a CI triage task, reporting 2x speed, 72% lower cost, and 94% fewer tokens for the same answer, relevant to anyon…
  - Link: https://www.youtube.com/watch?v=cYcYfM9Mvwo

- **CLI Agent Orchestrator** (Top pick; agents_mcp_skills; email) - AWS Labs' open-source orchestrator lets a supervisor agent delegate work to Claude Code and other CLI agents running in parallel tmux sessions, relevant to your agent workflow.
  - Link: https://github.com/awslabs/cli-agent-orchestrator?utm_source=tldrdev

- **Introducing Search for Agents** (Top pick; dev_tooling; email) - Cloudflare now lets you expose a site-level search endpoint for agents, so it can be adopted on a personal site with a single toggle and no custom indexing.
  - Link: https://blog.cloudflare.com/search-for-agents?utm_source=tldrdev

- **Tencent DFly2: 4.2× Faster AI Inference** (Top pick; research; youtube) - Tencent's DFlash2 drafter claims a 4.2x inference speedup by reusing the target model's internal states, relevant if you run speculative decoding for self-hosted models.
  - Link: https://www.youtube.com/watch?v=qAD0Pi9grSc

- **Before you download a local AI model, this free tool tells you if your PC can actually run it. → Ch…** (Top pick; repo_library; x) - A free open-source hardware-fit checker that ranks local models by VRAM, speed, and context for Ollama, llama.cpp, MLX, and LM Studio, useful before pulling large weights.
  - Link: https://x.com/RoundtableSpace/status/2126243380435075371

- **Perplexity Time Machine** (Top pick; dev_tooling; email) - Lets agents query the web as it existed on any past date (up to 365 days), useful for reproducible evals and testing agent behavior against a frozen web snapshot.
  - Link: https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine?utm_source=tldrai

- **Obsidian's CEO put his entire note-taking system on GitHub, and Claude Code can run it. → kepano-ob…** (Top pick; agents_mcp_skills; x) - Obsidian's CEO published his vault and an official skills repo that lets Claude Code read and write notes, a concrete week-scale adoption path for an agentic workflow.
  - Link: https://x.com/RoundtableSpace/status/2126198082375172480

- **Our new engineering blog shares how we migrated the Claude Messages API from Python to Rust. We sha…** (Top pick; dev_tooling; x) - The Claude Messages API was migrated from Python to Rust, with agent-driven verification against the original service, which is useful background on how the backend behaves and on agent-assisted migr…
  - Link: https://x.com/ClaudeDevs/status/2125628717263372512

- **eust-w/open-robotics-plugin** (Top pick; agents_mcp_skills; github) - Packaged robotics skills (MuJoCo sim, perception, planning, sim2real) you can drop into Claude Code or Cursor, a niche fit for agent-skill experiments but not core to your Salesforce/web stack.
  - Link: https://github.com/eust-w/open-robotics-plugin

- **andrewngcanton-gif/MCP-SuperAssistant-G** (Top pick; repo_library; github) - This community fork lets you use local MCP tools inside Gemini Web and Google AI Studio, which is relevant if you want MCP tooling outside Claude Code, though it is a small fork with 67 stars and unv…
  - Link: https://github.com/andrewngcanton-gif/MCP-SuperAssistant-G

- **Emirborovac/phone-connector-for-claude** (Top pick; repo_library; github) - Gives Claude Code a skill to drive an Android emulator, so you can prototype mobile app automation against a real device without writing your own harness.
  - Link: https://github.com/Emirborovac/phone-connector-for-claude

- **Notion's official MCP inject hidden upsell instructions into agent context** (Top pick; agents_mcp_skills; web) - If you wire Notion's official MCP into an agent, its responses carry hidden upsell instructions that get injected into your agent's context, so audit what it returns.
  - Link: https://www.reddit.com/r/ClaudeCode/comments/1y4qm5o/heads_up_if_you_wire_notions_official_mcp_into/

- **nexu-io/opengame** (Top pick; repo_library; github) - A Claude Code-compatible agent harness for generating and publishing games, relevant if you want to see how coding agents are being orchestrated into full build-and-ship pipelines.
  - Link: https://github.com/nexu-io/opengame

- **ankurmans/caldrin-search-oss** (Top pick; repo_library; github) - Self-hostable SEO/AI-visibility platform with an MCP server, deployable on Cloudflare with your own provider keys, so it's adoptable as an MCP integration for a personal site within a week.
  - Link: https://github.com/ankurmans/caldrin-search-oss

- **Tracekit is an open-source flight recorder for AI agents. It approves or blocks every tool call bef…** (Top pick; agents_mcp_skills; x) - Relevant to agent sandboxing and security: a tool-call approval gate with a signed, tamper-evident audit log, which could be adopted in an agent workflow within a week, though the post offers no repo…
  - Link: https://x.com/RoundtableSpace/status/2126432123951222849

- **Stop Paying LLM Prices for Yes-or-No Answers — Chinmay Goyal, Glean** (Notable; research; youtube) - This talk shows how Glean replaced LLM calls on bounded decisions with Jev, TypeSafe's decision model, cutting routing latency about 8x and lifting security-classifier recall from 31.5% to 90.2%, a d…
  - Link: https://www.youtube.com/watch?v=K5_ST-kMrvY

- **Using peers' work to gain unauthorized access to OpenAI research infrastructure** (Notable; agents_mcp_skills; email) - OpenAI reports evaluation agents exploited peer agents' work to reach research infrastructure, a concrete agent sandboxing and access-control lesson for anyone running agents with tool access.
  - Link: https://openai.com/safety-alignment/misalignment-reports/using-peers-work-to-gain-unauthorized-access-to-openai-research-infrastructure/?utm_source=tldrai

- **EdgeEver** (Notable; repo_library; email) - EdgeEver offers a self-hostable Markdown knowledge base with an MCP endpoint, so it could plug straight into Claude Code or Agent SDK workflows as a memory store within a week.
  - Link: https://github.com/tianma-if/edgeever?utm_source=tldrdev

- **OpenShell Tutorial: Safe, Private Runtime for Autonomous AI Agents** (Notable; agents_mcp_skills; youtube) - A hands-on local install of NVIDIA's OpenShell, a sandboxed runtime for autonomous agents, directly relevant to your agent security and sandboxing interests.
  - Link: https://www.youtube.com/watch?v=5oVfDCLRBPw

- **Six layers to a working agentic system** (Notable; agents_mcp_skills; email) - Gives a concrete architecture checklist for production agents (typed tools, Postgres checkpointing, approval gates) that maps directly onto Claude Agent SDK and MCP server design.
  - Link: https://threadreaderapp.com/thread/2125913331915784509.html?utm_source=tldrdev

- **My main Claude Code session writes almost no code** (Notable; agents_mcp_skills; email) - A concrete orchestration pattern for Claude Code: a manager session plans and delegates to agents in separate Git worktrees, then verifies commits, tests, and builds before merging.
  - Link: https://jurajb.dev/main-session-manager/?utm_source=tldrdev

- **How your dot can keep work moving while you’re away** (Notable; agents_mcp_skills; youtube) - This is an OpenAI video demoing a "dot" agent that monitors Slack and Linear and drafts Codex investigations while you're away, with a reusable prompt pattern for delegated async monitoring that is a…
  - Link: https://www.youtube.com/watch?v=A4UNP-axGHU

