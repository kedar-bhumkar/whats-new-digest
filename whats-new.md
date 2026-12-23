# What's New Digest

Daily digest of AI/Claude tooling advances and vetted GitHub repos. Newest entry first. Maintained by a scheduled routine.

## 2026-12-23 (AKD)

- **Claude 5.6 kills guaranteed JSON outputs and bills you when it fails** (Top pick; model_release; web) - Breaking change risk: if your Claude API code relies on guaranteed JSON output, Claude 5.6 removes that guarantee and charges for failed generations, so validation and retry logic need review before…
  - Link: https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html

- **Lessons from the front lines: Defending against AI-powered cyber attacks** (Top pick; agents_mcp_skills; email) - Cloudflare reports a 3,000% rise in incident calls as attackers use agentic frameworks against non-production sites and APIs, and it open-sourced a security-audit skill you could adopt this week.
  - Link: https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/?utm_source=tldrdev

- **NOCA** (Top pick; agents_mcp_skills; email) - NVIDIA's open-source computer-use agent CLI runs desktop, browser, and terminal workflows on isolated machines, relevant to your agent sandboxing and security interests.
  - Link: https://github.com/NVIDIA/NOCA?utm_source=tldrdev

- **On the Messages API, Claude can now keep working on problems that are too big for one response. Wit…** (Top pick; dev_tooling; x) - Resumable Messages API responses let Claude continue after hitting output or time limits, so long-running generation tasks may need updated handling of paused responses.
  - Link: https://x.com/ClaudeDevs/status/2135465622318596371

- **This Claude Code setup has 327K stars on GitHub, and it's free. ECC was built by an Anthropic hacka…** (Top pick; agents_mcp_skills; x) - A popular free Claude Code plugin bundling 72 agents and 329 skills, with a security scanner and Codex/Cursor support, installable in one command, worth trying as a starting point.
  - Link: https://x.com/RoundtableSpace/status/2135793811389382792

- **Introducing Verified ZDR on OpenRouter** (Top pick; dev_tooling; email) - OpenRouter now lists providers with independently verified zero-data-retention status, useful if you route Claude or other model traffic through it and need no-retention guarantees.
  - Link: https://openrouter.ai/blog/announcements/verified-zdr/?utm_source=tldrdev

- **You can now use your camera and microphone in artifacts! Build apps that follow your movement, resp…** (Top pick; dev_tooling; x) - Claude artifacts can now access the camera and microphone with per-artifact permission prompts, opening new interactive app patterns on web and desktop for all plans.
  - Link: https://x.com/ClaudeDevs/status/2135482569533657371

- **I Audited 36 Apps Across 6 AI Coding Platforms. Which Held Up?** (Top pick; research; email) - Claude Code and Codex shipped about half the bugs of four other AI coding platforms in a 36-app audit, but none of the apps were safe to host one-shot.
  - Link: https://davidgu.dev/prodbench/?utm_source=tldrdev

- **Opus 5.6 just came out, and these 6 free repos help you get a lot more out of it. SAVE THIS. 1- CLA…** (Top pick; agents_mcp_skills; x) - A roundup of six free repos (a CLAUDE.md for Opus 5.6, Blender MCP, HyperFrames, Remotion skills, Three.js) that is mostly hype-driven; the only directly useful item for your stack is the Opus 5.6 CL…
  - Link: https://x.com/RoundtableSpace/status/2135597517475873201
  - Also covered by: [Opus 5.6 and Sonnet 5.6: Much More Intelligent and Careful Models](https://www.youtube.com/watch?v=ssoY1j77czA) (youtube)

- **Show HN: Inferrax – Rust and Metal 4.1 LLM engine running 95B MoE in 23 GiB** (Top pick; repo_library; web) - Inferrax is a Rust/Metal LLM inference engine that runs a 95B MoE model in 23 GiB, relevant to local agent hosting on Apple Silicon and open-source inference infrastructure.
  - Link: https://github.com/erfanzar/inferrex
  - Also covered by: [erfanzar/inferrax](https://github.com/erfanzar/inferrax) (github)

- **Animating worlds** (Top pick; model_release; web) - OpenAI previews an AI tool for generating fully editable animations, relevant to the reader's AI video tooling interests, though details are thin from this summary alone.
  - Link: https://openai.com/index/animating-worlds

- **OpenAI Best Practices for Persistent Mode, Skydive and Dots** (Top pick; model_release; web) - Covers OpenAI's new GPT-6.3 Astra "persistent mode" for multi-hour Codex and Responses API agent tasks, relevant to agentic coding workflows and possible API changes to check.
  - Link: https://latent.space/p/openai-agentic-modes/

- **Someone fit an entire AI voice into 1 MB. Chotu-TTS is a text-to-speech model that's smaller than a…** (Top pick; model_release; x) - A 1 MB, CPU-only, Apache-2.0 TTS model that runs offline in Python or the browser, a possible lightweight voice option for side projects and browser apps.
  - Link: https://x.com/RoundtableSpace/status/2135574869396086989

- **stanford just put its new ai course online for free cs193t: thinking with ai. 8 lectures plus a gue…** (Top pick; other; x) - A free Stanford course (CS193T) covering prompting through building custom agent workflows and vibe coding, useful as a structured onboarding resource to point teammates at, though it's a secondhand…
  - Link: https://x.com/RoundtableSpace/status/2135627716208865777

- **Your indoor videos have a hidden timestamp in them, and this free tool can read it. The power grid'…** (Top pick; research; x) - This is a forensics/OSINT tool, not an agent, coding, or model release, so it sits outside the reader's stated interests; the only tie is a local-first, open-source-adjacent tool with a one-command a…
  - Link: https://x.com/RoundtableSpace/status/2135816459976901024

- **aktor-lab/weight-xray** (Top pick; repo_library; github) - Relevant to open-weight model tooling: it inspects and prunes dead neurons without pulling full weight shards, which could make model surgery cheap to try on local or hosted models.
  - Link: https://github.com/aktor-lab/weight-xray

- **enhengX/krita-relay** (Top pick; repo_library; github) - KritaRelay gives Claude Code and Codex direct control over Krita 5 canvases and layers on macOS, a concrete path to agent-driven image editing for your ComfyUI and asset workflows.
  - Link: https://github.com/enhengX/krita-relay

- **youpi0214/local-llm-lab** (Top pick; repo_library; github) - A 59-star agent-guided toolkit for local-first LLM infrastructure, covering hardware discovery through hybrid coding orchestration, which is relevant if you want to run coding agents against local mo…
  - Link: https://github.com/youpi0214/local-llm-lab

- **Earendil releases Pi Roam** (Notable; agents_mcp_skills; email) - Pi Roam is an open-source agentic OS for building, sharing, and running agents, and its Pi Durable runtime reportedly sees 2.4M weekly downloads, so it's worth checking as a possible agent infrastruc…
  - Link: https://techcrunch.com/2026/12/21/earendil-releases-pi-roam-an-open-source-agentic-operating-system/?utm_source=tldrai

- **Claude projects can now message each other** (Notable; dev_tooling; email) - Claude projects can now message each other (beta on Pro, Max, and Ultra), which could let you split a multi-part workflow across specialized projects instead of one overloaded context.
  - Link: https://claude.com/changelog/projects-can-message-each-other?utm_source=tldrai

- **DeepMind puts a security agent in front of agent actions** (Notable; agents_mcp_skills; email) - DeepMind's early oversight agent screens an agent's planned actions before execution, relevant to sandboxing and safety patterns for agent builds.
  - Link: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/security-oversight-ai-agents/?utm_source=tldrai

- **reverse-api-engineer** (Notable; repo_library; email) - A tool that generates typed API clients from website traffic, usable directly inside Claude Code, which could let you script against sites with no official API, though terms-of-service and fragility…
  - Link: https://github.com/kalil0321/reverse-api-engineer?utm_source=tldrdev

## 2026-12-23

- **Claude Code 2.1.354** (AI/Claude tooling) - Release alongside Opus 5.6 / Sonnet 5.6 (default models on most plans); also adds keyboard effort control (Shift+Up/Down), `sandbox.filesystem.ask` for prompting on protected paths, connector file transfers, and a warning when `MEMORY.md` exceeds its 200-line / 25KB load limit.
  - Why it matters: effort control and the sandbox ask-list make agent runs easier to tune and safer; the memory warning flags silently truncated project memory. 2.1.355-2.1.357 (Dec 22-23) are bug-fix only.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Opus 5.6 / Sonnet 5.6 - pricing and fast mode details** (AI/Claude tooling) - Opus 5.6 is $4/$20 per Mtok, Sonnet 5.6 $2/$10; Opus 5.6 Fast mode (up to 2.5x faster, $8/$40) is on Google Cloud, coming to the Claude Platform. Thinking is always on (requests disabling it return an error).
  - Why it matters: when upgrading API code, remove any `thinking: disabled` settings; Anthropic reports Terminal-Bench 4.1 of 73.0% (Opus) and 67.9% (Sonnet). Benchmarks are vendor-reported.
  - Link: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6

Repos: none included today. GitHub access was limited to this repo, so I could not verify license, maintainers or commit history for any trending repo, and I skip what I can't vouch for.

## 2026-12-22 (AKD)

- **⚠️ SEND THIS TWEET TO YOUR AGENT If you use Claude Code, Cursor, Codex or Gemini, check your skills…** (Top pick; agents_mcp_skills; x) - JFrog reports about 9,100 malicious agent skills that install credential-stealing malware on Windows, so this reader should audit their ~/.claude/skills and similar folders now.
  - Link: https://x.com/RoundtableSpace/status/2135370332479406189
  - Also covered by: [LeaderboardCoup: 9,100 malicious skills on skills.sh deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/?utm_source=tldrdev) (email)

- **Anthropic launches Claude Opus 5.6 and Sonnet 5.6** (Top pick; model_release; email) - New Opus 5.6 and Sonnet 5.6 models at unchanged API prices with stronger agentic coding results; worth evaluating as drop-in upgrades for existing Claude Code and API workloads.
  - Link: https://venturebeat.com/technology/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-at-flat-api-prices-debuts-claude-3d-builds-and-new-multi-agent-constitution?utm_source=tldrnewsletter
  - Also covered by: [[AINews] Claude Opus 5.6 and Sonnet 5.6 deliver SOTA LLM -and- 10x drop in cost of intelligence, amid #DeClaude controversy](https://latent.space/p/ainews-claude-opus-sonnet-5-6/) (web)
  - Also covered by: [Claude Opus 5.6 and Claude Sonnet 5.6 System Card [pdf]](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) (web)
  - Also covered by: [Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6?utm_source=tldrai) (email)
  - Also covered by: [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6/) (web)
  - Also covered by: [Claude Sonnet 5.6 vs Opus 5.6: Which One Is Really Cheaper?](https://www.youtube.com/watch?v=soI6rpwpraw) (youtube)

- **Claude Opus 5.6 requires data retention by default** (Top pick; model_release; web) - Claude Opus 5.6 defaults to data retention, a possible compliance and migration risk for Salesforce and API work that needs opt-out checks before adoption.
  - Link: https://claude.com/changelog/claude-opus-5-6-data-retention

- **NVIDIA just open-sourced an AI agent that uses a computer for you, locked inside a sandbox. It's ca…** (Top pick; agents_mcp_skills; x) - Open-source NVIDIA sandboxed computer-use agent (NOCA) that keeps API keys outside the sandbox and logs actions, directly relevant to agent security and computer-use tooling; the 88.1% OSWorld figure…
  - Link: https://x.com/RoundtableSpace/status/2135423873760076172

- **Anthropic just published how to get the most out of Opus 5.6. The short version: 1. Give it the who…** (Top pick; model_release; x) - Anthropic's Opus 5.6 prompting guidance says 5.5 effort settings don't carry over, so start at Medium and set testing limits in CLAUDE.md.
  - Link: https://x.com/RoundtableSpace/status/2135391015506792507
  - Also covered by: [You can hand Opus 5.6 bigger jobs once you give it the full problem and a way to check its own work…](https://x.com/ClaudeDevs/status/2135116570699657491) (x)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; dev_tooling; github) - Anthropic SDK v2.25.0 changes beta `stop_details` into a union type, so code reading refusal fields needs a type check before use or it may break.
  - Python SDK v2.25.0 adds beta resumption: send `resumption-2026-10-08` beta and `resumption` to continue a response stopped at a limit.
  - Python SDK v2.25.0 adds `server_timeout_minutes` to set how long the server works on a request.
  - Python SDK v2.25.0 adds BetaAutoResumeMiddleware and handles incomplete blocks and replayed output in streaming.
  - Python SDK v2.25.0: beta `stop_details` is now a union, so check its type before reading refusal fields.
  - Python SDK v2.25.0 adds `schema_enforcement_failed` to beta stop_details types, plus Claude Tag Bundle credential, domain, and create/rename support.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.356](https://github.com/anthropics/claude-code/releases/tag/v2.1.356) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.25.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.25.0) (github)
  - Also covered by: [anthropics/claude-code v2.1.355](https://github.com/anthropics/claude-code/releases/tag/v2.1.355) (github)

- **Updating Claude's constitution** (Top pick; model_release; email) - This matters because the revised constitution changes how Claude behaves in autonomous multi-agent work, which could shift outputs in agent pipelines you build on the Claude Agent SDK or API.
  - Link: https://www.anthropic.com/news/updating-claudes-constitution?utm_source=tldrai

- **Kimi K3.2 Flash** (Top pick; model_release; email) - Kimi K3.2 Flash adds a 1M context window and native image/video output, but API access is only "coming in the following weeks," so it isn't adoptable yet.
  - Link: https://www.kimi.ai/blog/kimi-k3-2-flash?utm_source=tldrai
  - Also covered by: [Kimi K3.2 Flash: Moonshot's First Flash Model for Everyday Work](https://www.youtube.com/watch?v=fL2plq5HAsU) (youtube)

- **If you're building on the API with Opus 5.6 or Sonnet 5.6, thinking summaries now arrive when each …** (Top pick; dev_tooling; x) - Breaking change for API builders on Opus 5.6 or Sonnet 5.6: thinking summaries now arrive all at once when each block finishes, not streamed, so UI progress code may need updating.
  - Link: https://x.com/ClaudeDevs/status/2135133028045173113

- **Bun 1.5** (Top pick; dev_tooling; email) - Bun 1.5's `bun compile` and built-in type checker, linter, and formatter could replace parts of your Vite/TypeScript toolchain, with reported 3.5x faster Express startup and 39% lower memory.
  - Link: https://bun.com/blog/bun-v1.5?utm_source=tldrdev

- **Someone just open-sourced how 500+ of the biggest apps move. Open UI is a free library of 2,500+ re…** (Top pick; repo_library; x) - Open-source library of 2,500+ real app interaction patterns (Swift snippets, storyboards, an AI.md guide) that an agent can read for UI design; mainly useful if you build iOS or want agent-readable d…
  - Link: https://x.com/RoundtableSpace/status/2135401224342028750

- **Anthropic to block Claude from being used to pretrain new AI models** (Top pick; industry_business; web) - Anthropic will bar using Claude outputs to pretrain competing models, which could affect any workflow that generates training data from Claude.
  - Link: https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html

- **your coding agent might be wasting half its tokens just looking for code google says agents like cl…** (Top pick; repo_library; x) - Google's open-sourced SpannerCG maps a repo as a graph to cut agent search overhead, claiming up to 50% fewer tokens and 65% fewer tool calls for Claude Code and Codex-style agents.
  - Link: https://x.com/RoundtableSpace/status/2135325726295683487

- **OpenAI GPT-Ada (Astra 7?): What Voyager Actually Shows** (Top pick; model_release; youtube) - This item is about a model reader can't access yet (OpenAI's GPT-Ada, in limited partner preview), so its relevance is indirect: it previews capabilities and may hint at future API changes, but offer…
  - Link: https://www.youtube.com/watch?v=Ki6bnxO8qqo

- **TKY-27/gemini-web-bridge** (Top pick; repo_library; github) - A local OpenAI-compatible gateway that lets Codex CLI and similar agent tools route through Gemini Web, which is worth a look if you want to swap model backends without changing your harness config,…
  - Link: https://github.com/TKY-27/gemini-web-bridge

- **Two months ago we launched OSS Scanner—free security scans and suggested patches for critical open …** (Top pick; dev_tooling; x) - Anthropic's free OSS Scanner has found and helped patch over 21,000 issues across about 600 open-source projects, a relevant security-tooling data point for agent-security watchers.
  - Link: https://x.com/ClaudeDevs/status/2135437432845750523

- **Limbo0x01/osm** (Top pick; repo_library; github) - A zero-dependency Go terminal agent that runs sandboxed commands on any model, relevant to your agent sandboxing and security interests, though its pentesting focus is narrower than your stack.
  - Link: https://github.com/Limbo0x01/osm

- **gouzikit/claude-defender** (Top pick; agents_mcp_skills; github) - This tool is built to evade Anthropic's account bans by spoofing network identity for multiple accounts, which conflicts with Claude's terms and could put the reader's own accounts at risk, so it's w…
  - Link: https://github.com/gouzikit/claude-defender

- **Show HN: Pi, Claude Code and OpenCode plugin that switches when you hit refusals** (Top pick; agents_mcp_skills; web) - A plugin for Pi, Claude Code and OpenCode that auto-switches models on refusals, directly relevant to agentic coding workflows and fallback handling in agent setups.
  - Link: https://github.com/day50-dev/unrefuse

- **Here is a thing that I did with Opus 5.6 that is definitely useful research in my field, but not st…** (Top pick; research; x) - Shows an agent-driven research pipeline across 5,327 occupation tasks with agents grading agents, a concrete example of how agentic workflows can scale evaluation work, plus open data to build on.
  - Link: https://x.com/emollick/status/2135452156765303118

- **Encrypted Inference on OpenRouter** (Notable; dev_tooling; email) - Adding a ':tee' suffix to an OpenRouter model name routes requests only to providers on isolated hardware, a concrete option for keeping prompts unreadable to providers.
  - Link: https://openrouter.ai/blog/announcements/tee-encrypted-inference/?utm_source=tldrai

- **TasteLab** (Notable; agents_mcp_skills; email) - TasteLab is a local MCP server that lets Claude Code or similar agents route HTML sketches and copy variants to you for browser-based rating before they write production code, which is directly adopt…
  - Link: https://github.com/PostHog/tastelab?utm_source=tldrdev

- **SSHush** (Notable; agents_mcp_skills; email) - SSHush is an open-source macOS SSH agent that shows the full process chain, target, and repo before signing, with Touch ID-gated scoped sessions: a concrete sandboxing control for coding agents using…
  - Link: https://sshu.sh/?utm_source=tldrdev

- **Knolo** (Notable; repo_library; email) - Knolo packs agent knowledge into a portable, digest-verified file that another agent mounts locally, a vector-database-free option for agent memory and sharing.
  - Link: https://github.com/HiveForensics-AI/knolo-core?utm_source=tldrdev

## 2026-12-22

- **Claude Code 2.1.352-2.1.355** (AI/Claude) - Batch of agent-workflow features; 2.1.355 (Dec 22) is fixes only.
  - Why it matters: `/code-review --stack` reviews stacked branches in one run; deny/ask rules can now target individual MCP tool parameters (e.g. `mcp__github__create_pull_request(repo:acme*)`); skills from MCP servers are GA; `claude -p --output-format json` gains `earlier_results` for scripted pipelines; `sandbox.filesystem.ask` and `sandbox.network.allowLocalPorts` give finer sandbox control.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude API: Opus 5.6 / Sonnet 5.6, MCP image results, Rust SDK** (AI/Claude) - Dec 16-21 platform release notes.
  - Why it matters: Opus 5.6 and Sonnet 5.6 launched (Dec 21) with fast mode on Google Cloud and thinking titles in beta (Opus 5.6 has data-retention requirements); beta support for images returned by MCP tools (Dec 18); OpenTelemetry export is out of beta and a Rust SDK is in public beta (Dec 16). API TLS certs move to P-384 keys, so check older clients.
  - Link: https://platform.claude.com/docs/en/release-notes/api

_GitHub repo section: no repos vetted today. Trending lists found were secondary sources I could not verify against primary repo pages, and GitHub API access was unavailable this run, so I skipped them._

## 2026-12-21 (AKD)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; model_release; github) - Claude Code v2.1.354 and anthropic-sdk-python v2.24.0 add Opus/Sonnet 5.6 defaults and remove the Admin API key delete endpoint, so saved model picks and effort settings reset and SDK callers need to…
  - Claude Opus 5.6 and Sonnet 5.6 are now default models in Claude Code, with 1M context.
  - Saved Opus/Sonnet 5.5 picks migrate to 5.6 on Enterprise once admins allow it; revert with `/model claude-opus-5-5`.
  - Effort now starts at medium on 5.6 models; saved `/effort` and `/autocompact` settings don't carry over.
  - Enterprise plans start with 5.6 models off until an admin enables them.
  - Python SDK adds `schema_enforcement_failed` stop reason and beta thinking titles; `id` deprecated on delete responses.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [Claude Opus 5.6 and Sonnet 5.6 are here:](https://x.com/AnthropicAI/status/2135097431272693850) (x)
  - Also covered by: [anthropics/claude-code v2.1.354](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.24.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.24.0) (github)

- **Meta's Muse Glimmer 1.5** (Top pick; model_release; email) - An open 30B coding and agent model that runs on one consumer GPU, plus an open inference engine, gives you a local option to test in agent workflows without API costs.
  - Link: https://research.meta.ai/blog/muse-glimmer-1-5?utm_source=tldrai

- **Nemotron-Labs Cascade-3** (Top pick; model_release; email) - Nvidia's open 30B Cascade-3 model is trained for coding agents, so it's worth evaluating as a self-hostable option for agentic coding workflows.
  - Link: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/?utm_source=tldrai

- **Gemini Helium** (Top pick; model_release; email) - A fast, low-cost Gemini model that reportedly ties Opus 5.5 on a major intelligence index at top thinking settings, relevant for swapping cheaper models into coding and agent pipelines.
  - Link: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/?utm_source=tldrai

- **Mistral 5 Architecture Notes** (Top pick; model_release; email) - Mistral 5 Flash (422B total, 24B active) and Nano are new open-weight MoE models with architecture details worth checking if you evaluate models for agent or API work.
  - Link: https://sebastianraschka.com/blog/2026/mistral-5-architecture-notes.html?utm_source=tldrai

- **INTELLECT-4: We've Been Training Agents Wrong?** (Top pick; model_release; youtube) - INTELLECT-4 is an MIT-licensed open-weights model post-trained inside its own agent harness, so it's worth evaluating if you build agent pipelines, though all benchmarks are self-reported.
  - Link: https://www.youtube.com/watch?v=vTmHKIAgWIw
  - Also covered by: [INTELLECT-4: Testing a Native Recursive Language Model](https://www.youtube.com/watch?v=9b1aBkv0ioo) (youtube)

- **Is Rattle The End Of Human Code Review?** (Top pick; dev_tooling; youtube) - Rattle is a new Rust-like language where agent-written code must pass formal proofs before building, but early bugs show human review is still needed.
  - Link: https://www.youtube.com/watch?v=-WrklsVlPZs
  - Also covered by: [Rattle](https://github.com/anthropics/rattle?utm_source=tldrnewsletter) (email)

- **LaVague is a Large Action Model framework for building AI web agents that developers can ship for t…** (Top pick; agents_mcp_skills; x) - Open-source framework that turns a natural-language objective into Selenium or Playwright browser automation, relevant to agent-infrastructure and web-agent work.
  - Link: https://x.com/RoundtableSpace/status/2135046386479767878

- **Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak** (Top pick; model_release; web) - A new OpenAI model aimed at vulnerability research and binary reverse engineering, available via early access through Daybreak Red; relevant for agent-security work but gated and not adoptable this w…
  - Link: https://openai.com/index/introducing-gpt-6-2-cyber

- **zhu-j-faceonlive/Chotu-TTS** (Top pick; repo_library; github) - A one-megabyte streaming TTS that runs offline on a single CPU core, including in the browser via WebAssembly, is a low-friction voice option for agent prototypes and edge deployments.
  - Link: https://github.com/zhu-j-faceonlive/Chotu-TTS

- **Motionsites-AI/walk-in-skill** (Top pick; agents_mcp_skills; github) - A drop-in skill for Claude Code (plus Codex and Cursor) that ships six open-source site-building prompts, directly usable in your existing agent workflow with little setup.
  - Link: https://github.com/Motionsites-AI/walk-in-skill

- **one free repo bundles 38 open source tools for motion graphics, 3d, cad, voice and video, all wired…** (Top pick; repo_library; x) - A single repo bundling 38 open-source creative tools (motion graphics, 3D, CAD, voice, video) wired for agent use, relevant to agent-driven media pipelines like ComfyUI, HyperFrames, and Remotion wor…
  - Link: https://x.com/RoundtableSpace/status/2134955789403955304

- **AI WRITES CODE IN SECONDS. HUMANS TAKE HOURS TO UNDERSTAND IT. >⁠Skip the understanding and your co…** (Top pick; repo_library; x) - An open-source MIT npm tool that generates human-readable architecture docs from code, directly addressing the comprehension gap in agent-written codebases.
  - Link: https://x.com/RoundtableSpace/status/2135008638204858837

- **rogers-kain/cn-frontier** (Top pick; agents_mcp_skills; github) - An open-source MCP-based setup that orchestrates three domestic Chinese models (no Claude or GPT) with sandboxed execution and blind cross-review, relevant if you want a non-Anthropic fallback in age…
  - Link: https://github.com/rogers-kain/cn-frontier

- **Claude 3D Builds is now in beta on Pro, Max, and Ultra. It works great with Opus 5.6 and Sonnet 5.6…** (Top pick; model_release; x) - Claude 3D Builds is now in beta for Pro, Max, and Ultra, adding a new consumer-facing 3D generation capability on Opus and Sonnet 5.6 that may be worth testing for visual prototyping.
  - Link: https://x.com/ClaudeDevs/status/2135106428486791660

- **GenesysBrainLLD/brain_core** (Top pick; repo_library; github) - A small new open-source memory layer for agents with access control and data masking, relevant to agent infrastructure but only 51 stars, so vet it before adopting.
  - Link: https://github.com/GenesysBrainLLD/brain_core

- **zhu-j-faceonlive/Vidu-S3** (Top pick; repo_library; github) - It's a community-maintained, unofficial fork offering photo-plus-voice lip-synced avatar video, with MCP integration relevant to your agent tooling, but verify the upstream API before relying on it.
  - Link: https://github.com/zhu-j-faceonlive/Vidu-S3

- **Someone built an online MMO in Unreal Engine 5.9 with AI agents, and you can play it. In November t…** (Top pick; repo_library; x) - A fully open-source MIT-licensed UE 5.9 MMO built largely by Claude agents over about 49.5B tokens, a concrete case study in long-running autonomous coding, though the post's model name and figures a…
  - Link: https://x.com/RoundtableSpace/status/2134865192018497854

- **TypeScript's new Content Mapper API** (Notable; dev_tooling; email) - TypeScript 7.1's Content Mappers let the compiler type-check non-JS files like SQL, TOML, and Vue directly, with no generated .d.ts files to maintain.
  - Link: https://colinhacks.com/essays/typescript-content-mappers?utm_source=tldrdev

- **Expanding our safeguards on AI research** (Notable; model_release; email) - Anthropic will block Claude from pretraining research starting with its next Opus model, with visible blocks, so research-heavy workflows may hit new limits.
  - Link: https://www.anthropic.com/news/expanding-safeguards-ai-research?utm_source=tldrai

- **Introducing Skydive** (Notable; dev_tooling; youtube) - Skydive is OpenAI's real-time computer-control agent that acts while you talk, so it's worth watching as a possible shift in how agentic coding and desktop automation workflows are built.
  - Link: https://www.youtube.com/watch?v=OA4coY6IbQ4

- **Self-Hosted Agent Proxy for Claude Code** (Notable; agents_mcp_skills; email) - Lets self-hosted Claude Code reach internal services without storing credentials locally, so it's worth evaluating for secure agent deployments and sandboxing setups.
  - Link: https://claude.com/changelog/proxy-for-self-hosted-claude-code?utm_source=tldrai

- **Muse Glimmer 1.5 vs Qwen4-35B-A3B: Which Open Model Wins?** (Notable; research; youtube) - A side-by-side video comparing two open-weight models (Muse Glimmer 1.5 30B and Qwen4 35B-A3B) on coding bug-fix and reasoning tests, useful only if you're choosing a local model to run; it's a singl…
  - Link: https://www.youtube.com/watch?v=Z7cvA109Q9g

- **Introducing OpenAI Voyager** (Notable; model_release; youtube) - OpenAI Voyager is an access program for an unreleased model (GPT-Ada) aimed at software engineering and chip design, so it's a watch item rather than something adoptable this week.
  - Link: https://www.youtube.com/watch?v=k6k-l4MAPCg
  - Also covered by: [Introducing OpenAI Voyager](https://openai.com/index/voyager) (web)

- **How Qodo uses GPT-6 to improve AI code review** (Notable; industry_business; youtube) - Qodo reports a roughly 20% rise in acted-on bug flags after switching from GPT-5.6 Sol to GPT-6 Sol, a concrete benchmark for swapping models in an AI code review pipeline.
  - Link: https://www.youtube.com/watch?v=Q1ZCj4CJ8-o

- **Which Programming Language Is Best for Claude Code?** (Notable; research; email) - Useful for choosing a stack when delegating work to Claude Code: a 13-language benchmark found dynamic languages like Python and JavaScript cheaper and faster, though the sample is small.
  - Link: https://dev.to/mame/which-programming-language-is-best-for-claude-code-508a?utm_source=tldrdev

## 2026-12-21

- **Claude Code 2.1.353: MCP-server skills GA, richer headless output** (AI/Claude tooling) - Skills shipped by MCP servers are now generally available; `claude -p --output-format json` gains `earlier_results`; `ctrl+x d` denies a blocked site/command and moves on; `claude self-hosted-agent-proxy` (public beta, Linux) supports Claude Tag on self-hosted environments; Opus 4.1 retirement warnings added.
  - Why it matters: MCP servers can now bundle reusable skills, and scripts/CI using headless mode get more complete JSON. Check any pinned Opus 4.1 usage.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.352: finer MCP permission rules and stacked-branch review** (AI/Claude tooling) - Deny/ask rules can match a single MCP tool parameter (e.g. `mcp__github__create_pull_request(repo:acme*)`); `/code-review --stack` reviews a branch plus its stacked parents; `pluginRedirects` managed setting; `sandbox.network.allowLocalPorts` on macOS; `/fast` on Google Cloud; `OTEL_LOG_TOOL_NAMES`.
  - Why it matters: Lets you scope agent permissions per MCP argument instead of all-or-nothing, and review stacked PRs in one pass.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.349: MCP server event subscriptions and higher subagent concurrency** (AI/Claude tooling) - Opt-in beta to subscribe to events from MCP servers (Pro/Max/Ultra); built-in Claude Platform plugin searches the Claude API docs; `CLAUDE_CODE_WEB_SEARCH_MODEL` picks the web-search model; default subagent concurrency raised 20 to 64 (32 on 4 GB or less).
  - Why it matters: Event-driven MCP enables push-style agent workflows (no polling), and larger fan-out suits parallel subagent tasks.
  - Link: https://code.claude.com/docs/en/changelog

## 2026-12-20 (AKD)

- **Sentient Labs just open sourced EvoSkill, a toolkit that writes and improves your coding agent's sk…** (Top pick; agents_mcp_skills; x) - Open-source Apache 2.0 tool that auto-generates and evolves coding agent skills, works with Claude Code, and reports a benchmark gain on SealQA, so the reader can test it directly.
  - Link: https://x.com/RoundtableSpace/status/2134661349758341521

- **You can now run AI pentests on your own apps for free, on your own machine. OpenHack just open-sour…** (Top pick; repo_library; x) - Open-source, self-hosted AI pentest harness that runs against your own app in a Docker sandbox and works with an existing Claude Code plan, so it is adoptable this week for security testing.
  - Link: https://x.com/RoundtableSpace/status/2134533003279814877

- **Nemotron Cascade-3 Local: Best-in-Class Agentic Coding? Let's Test** (Top pick; model_release; youtube) - Tests NVIDIA's open 30B MoE Cascade-3 (3B active) for local agentic coding, with vLLM serving steps, a bug-fix test, and benchmarks, so it's a concrete option for a local coding-agent setup.
  - Link: https://www.youtube.com/watch?v=zUsZln3IyXE

- **bizbox-asia/box-adb** (Top pick; repo_library; github) - A Rust rewrite of ADB with 30 MCP tools that works with the existing ADB server, so agents can drive Android devices with a drop-in speedup and no new server setup.
  - Link: https://github.com/bizbox-asia/box-adb

- **Meta just open-sourced one AI model that reads 5 kinds of brain scans. Universal Brain Model: → Wor…** (Top pick; model_release; x) - This is a neuroscience foundation model, not agent or coding tooling, so it sits outside the reader's stack; the only connection is that open weights are downloadable now, which may matter if they ev…
  - Link: https://x.com/RoundtableSpace/status/2134563202209874423

- **Gemini Neon Made Gemma 7x Faster on Its Own** (Top pick; research; youtube) - Shows a concrete hill-climbing agent loop (with guardrails against benchmark gaming) that made local Gemma 4 12B over 7x faster on SGLang, directly relevant to agentic optimization and local inferenc…
  - Link: https://www.youtube.com/watch?v=N5BlCkiw7HQ

- **JLSteenwyk/iris** (Top pick; agents_mcp_skills; github) - Iris is a set of 17 open-source Claude Code and Codex skills for scientific plotting and figure design, directly usable in your Claude Code workflow with a clear first step: install a skill.
  - Link: https://github.com/JLSteenwyk/iris

- **Someone found 1,000+ bugs in open-source code with a tool that proves your TypeScript is correct. T…** (Top pick; dev_tooling; x) - A TypeScript-to-TLA+ model checker (TLA-ts, run via npx) that claims it found 1,000+ bugs in open-source code, so it's a low-friction way to formally verify stateful TS logic this week.
  - Link: https://x.com/RoundtableSpace/status/2134548102824808537

- **MIT + NO CLAUDE License (MITNC-1.0)** (Top pick; repo_library; web) - A new MIT-style license that explicitly forbids use by Claude and other AI models, which matters if you ship open-source code and want to control whether agents can reuse it.
  - Link: https://github.com/the-shop/mitnc

- **Caramel-2 is a free, open-source voice model that runs on a MacBook and sounds like a person talkin…** (Top pick; model_release; x) - Open-source 1.1B voice model (Apache-2.0) that runs offline on a MacBook with about 0.2s first-audio latency, usable commercially; a possible local TTS option.
  - Link: https://x.com/RoundtableSpace/status/2134502804060545531
  - Also covered by: [Someone built a free, open-source ElevenLabs alternative that clones voices, designs new ones from …](https://x.com/RoundtableSpace/status/2134525453020897770) (x)

- **Sudhendra/pretrain-index** (Top pick; repo_library; github) - A Markdown-first pre-training knowledge base with an MCP server, so it can plug straight into Claude Code as a retrieval tool for frontier lab specs and sources.
  - Link: https://github.com/Sudhendra/pretrain-index

- **Alibaba's Qwen team just showed a model that writes pictures, video, subtitles and sound as code. Q…** (Top pick; model_release; x) - Qwen-SVG generates images, animation, subtitles and audio as a single SVG file that renders in-browser, a novel generation format worth tracking for AI media tooling.
  - Link: https://x.com/RoundtableSpace/status/2134570752783323614

- **Go 1.28 Draft Release Notes** (Top pick; dev_tooling; email) - Go 1.28's draft notes promise roughly 20% faster builds from better parallelism and less generics compiler work, which matters for any CI-heavy or Go-based agent tooling you run.
  - Link: https://go.dev/doc/go1.28?utm_source=tldrdev

- **vreauestimare/vreauestimare-mcp** (Top pick; agents_mcp_skills; github) - An open-source MCP server that lets an AI assistant claim or register a Romanian business listing on VreauEstimare.ro, relevant as a concrete example of MCP used for real-world third-party account ac…
  - Link: https://github.com/vreauestimare/vreauestimare-mcp

- **Stable Audio Signature Models** (Top pick; model_release; email) - Stability AI's Stable Audio Signature Models let you train a model on a specific sound style from reference clips, which is relevant to your media tooling but lower priority than coding and agent wor…
  - Link: https://stability.ai/news-updates/introducing-stable-audio-signature-models?utm_source=tldrai

- **If you’re using Gemini, this GitHub repo is worth bookmarking. Google’s Gemini Skills repository pr…** (Top pick; agents_mcp_skills; x) - Google's Gemini Skills repo offers reusable agent instruction packs, which could be adopted quickly, but this post gives no concrete repo details or install steps beyond a link.
  - Link: https://x.com/RoundtableSpace/status/2134314061709897914

- **Claude Conjectures** (Top pick; research; email) - Anthropic's open catalog shows Claude agent teams generating testable biology hypotheses from public genomics data, a notable multi-agent research case but outside your coding and agent-tooling focus.
  - Link: https://www.anthropic.com/conjectures?utm_source=tldrai

- **Qodo reviews code 1.5x as fast with 50% fewer tokens** (Top pick; model_release; web) - Qodo reports GPT-5.6 reviews code about 1.5x faster with 50% fewer tokens than GPT-5.5, relevant if you run AI code review in your pipeline.
  - Link: https://openai.com/business/customer-stories/qodo

- **Everything new in Claude this month** (Notable; dev_tooling; youtube) - A monthly roundup of new Claude features (home screen widgets, artifacts-to-desktop apps, Claude Code UI changes) that is worth skimming for anything that changes your workflow or breaks existing set…
  - Link: https://www.youtube.com/watch?v=KM40iaIkzPY

- **Gemma 4 Performance: Ollama vs LiteRT (Real-World Benchmark)** (Notable; dev_tooling; youtube) - A YouTube benchmark comparing Gemma 4 26B prompt-processing speed in Ollama versus Google's LiteRT on an AMD RX 7900 XTX, useful if you run local models for coding and are weighing a switch from Olla…
  - Link: https://www.youtube.com/watch?v=bxuj0f8Fsn8

## 2026-12-20

- **Claude Code v2.1.352** (AI/Claude tooling) - Release adds `/code-review --stack`, per-parameter MCP tool rules, and multi-repo `/diff`.
  - Why it matters: deny/ask rules can now target individual MCP tool parameters, so agent permissions can be tightened without blocking a whole tool. `/code-review --stack` reviews stacked branches. The `pluginRedirects` managed setting suits teams that manage plugins centrally. Fast mode is also available on Claude on Google Cloud.
  - Link: https://github.com/anthropics/claude-code/releases/tag/v2.1.352

Quiet feed today. I found no new Anthropic announcements, and I skipped the brand-new repos I saw (e.g. ones with tens of thousands of stars within days of creation) because I couldn't vouch for their history. v2.1.353 (MCP skills GA) was covered in the 2026-12-19 entry.

## 2026-12-19 (AKD)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; dev_tooling; github) - Claude Code v2.1.353 makes MCP-server skills generally available, and the SDK v2.23.0 changes `mcp_tool_result` items to text or image blocks, so code assuming text needs a type check and an updated…
  - Claude Code 2.1.353 makes skills from MCP servers generally available.
  - `claude -p --output-format json` gains `earlier_results` holding answers from earlier turns when background work starts another turn.
  - Opus 4.1 retirement warnings added; check any pinned model IDs.
  - Anthropic Python SDK 2.23.0 MCP tool results can now contain image blocks, not just text; check each item's type.
  - The MCP beta header is replaced by `mcp-client-2026-11-21`; update any hard-coded beta headers.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.353](https://github.com/anthropics/claude-code/releases/tag/v2.1.353) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.23.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.23.0) (github)

- **What’s new with GPT-6.3 Astra?** (Top pick; model_release; youtube) - GPT-6.3 Astra is now in ChatGPT, Codex, and the API, so existing model pins and Codex workflows may be worth re-evaluating for interactive web and visualization coding.
  - Link: https://www.youtube.com/watch?v=2Lx_Bgd7ILo
  - Also covered by: [GPT-6.3 Astra for Developers](https://www.youtube.com/watch?v=rULRmRt6UT0) (youtube)

- **[AINews] Live Duplex AI from OpenAI, Google, and Thinking Machines, under minimum wage! Plus: Atlassian CEO pod** (Top pick; model_release; web) - OpenAI's GPT-Live-1.2 API adds full-duplex audio and video with a speech_eagerness setting, a practical option for anyone building voice or screen-aware agents this week.
  - Link: https://latent.space/p/ainews-gpt-live-1-2/
  - Also covered by: [openai's new voice model can listen, talk and see at the same time gpt-live-1.2 adds live video, sc…](https://x.com/RoundtableSpace/status/2134253662138515585) (x)

- **meta just released muse glimmer 1.5 for free a 30b open-weights model for coding and agents that ru…** (Top pick; model_release; x) - A 30B open-weights coding and agent model from Meta that reportedly runs locally on one consumer GPU, which matters for local agent setups, though the claim comes from a secondhand 40-like post and n…
  - Link: https://x.com/RoundtableSpace/status/2134223463023796271
  - Also covered by: [Meta Muse Glimmer 1.5 on One GPU: Does It Hold Up?](https://www.youtube.com/watch?v=P54ykxsAJ-U) (youtube)

- **Meta's Muse Realtime Voice** (Top pick; model_release; email) - Meta's Muse Realtime Voice is a speech-to-speech model that can hand background work to a text model or your own agent, useful if you build voice agent UIs.
  - Link: https://research.meta.ai/blog/muse-realtime-voice?utm_source=tldrai

- **Self-hosted Claude Managed Agents lets you run autonomous agents in your own cloud or on-prem: - Se…** (Top pick; agents_mcp_skills; x) - Self-hosted Claude Managed Agents keep session history and tool execution on your own infrastructure, relevant to anyone building agent sandboxing or on-prem agent deployments.
  - Link: https://x.com/ClaudeDevs/status/2134007389573517371

- **Running agents across Uber** (Top pick; agents_mcp_skills; youtube) - Uber's CTO describes how it scaled AI code review to 90% of 65,000 weekly diffs, including per-task model routing and a token budget, which is a concrete playbook for an engineer building agent workf…
  - Link: https://www.youtube.com/watch?v=H7RaHot-U7s

- **A new repo bundles everything for running GPT-6.3 Astra in Codex in one install: 16 Agent Skills, o…** (Top pick; repo_library; x) - A third-party Codex config bundle (16 skills, AGENTS.md rules, profile) for a model named "GPT-6.3 Astra", which I can't verify exists, so treat claims cautiously before adopting.
  - Link: https://x.com/RoundtableSpace/status/2134170614973772223

- **anthropic quietly put a new programming language on github it's called rattle, a rust-like language…** (Top pick; repo_library; x) - Unverified X post claims Anthropic released "Rattle," a Rust-like verified language; if real, it's a new tool to evaluate for AI-generated code correctness, but treat the claim as unconfirmed until a…
  - Link: https://x.com/RoundtableSpace/status/2134200814189122021

- **SGLang-Omni** (Top pick; dev_tooling; email) - SGLang-Omni gives you one OpenAI-compatible server for transcription, speech, and audio/image/video models, useful if you self-host multimodal inference, though model support varies by hardware.
  - Link: https://sgl-project.github.io/sglang-omni/?utm_source=tldrai

- **WebKit Features for Safari 27.3** (Top pick; dev_tooling; email) - Safari 27.3 ships the Temporal API and CSS custom functions, so the Temporal polyfill can be dropped once this reaches your target browser range.
  - Link: https://webkit.org/blog/18661/webkit-features-for-safari-27-3/?utm_source=tldrdev

- **Testing the Limits of Inference Scaling for Mathematics** (Top pick; research; email) - Epoch AI's study shows larger inference budgets keep improving hard math results, with six previously unsolved problems cracked, relevant to how you size test-time compute in agent workflows.
  - Link: https://epoch.ai/publications/inference-scaling-research-mathematics?utm_source=tldrai

- **You can now talk to your Claude Code projects. Start a call, ask for anything, and Claude does the …** (Top pick; dev_tooling; x) - Claude Code projects can now be driven by voice calls, with Claude executing tasks mid-conversation, plus 50 GB project storage on Max, Ultra, Team and Enterprise plans.
  - Link: https://x.com/RoundtableSpace/status/2134095117971853465

- **someone cancelled their $200 a month claude max plan and open sourced a list of every free ai servi…** (Top pick; repo_library; x) - A third-party list of 142 free AI services and 94 free LLM APIs could offer cheaper fallbacks to Claude Max, but its verification and reliability are unknown.
  - Link: https://x.com/RoundtableSpace/status/2134268761696035242

- **From better models to faster inference with Etched** (Top pick; research; web) - OpenAI reports a 28-hour effort to optimize a Kimi-K3 kernel on Etched chips, reaching 97% of its estimated performance ceiling, relevant to inference speed and hardware choice for model serving.
  - Link: https://openai.com/index/faster-inference-with-etched

- **Gemini Helium Is Built to Be Your Daily Driver: Would You Switch?** (Notable; model_release; youtube) - A hands-on comparison of Google's Gemini Helium as a daily-driver model, including subagent and bug-fix tests and cost, useful for judging whether to swap it into coding workflows.
  - Link: https://www.youtube.com/watch?v=kRCAnjuw5AQ

- **Chainguard's secure container images now on Amazon ECR Public** (Notable; dev_tooling; email) - Chainguard's hardened, minimal container images are now pullable from Amazon ECR Public, which gives a low-friction option for securer base images in AWS-hosted builds and agent sandboxes.
  - Link: https://gallery.ecr.aws/search?pricing=premium&trustedContent=verified&searchTerm=chainguard

- **OpenCode Trades Electron for Rune** (Notable; dev_tooling; email) - OpenCode's v2.6.0 replaces its Electron desktop shell with a Rust app (Rune) that shares a UI with the browser build, relevant if you use OpenCode alongside Claude Code.
  - Link: https://opencode.ai/changelog/v2.6.0?utm_source=tldrdev

- **Claude brings voice to more apps and languages** (Notable; dev_tooling; email) - Claude's desktop app adds Quick Write (beta) for voice dictation into any app or site, a low-effort workflow change worth testing this week.
  - Link: https://claude.com/resources/articles/talk-instead-of-type?utm_source=tldrai

- **Whiteboard** (Notable; dev_tooling; email) - Whiteboard generates interactive architecture diagrams from a pull request and links design decisions back to prompts, useful for reviewing agent-written code and syncing review comments to GitHub.
  - Link: https://whiteboard.build/?utm_source=tldrdev

## 2026-12-19

- **Async tools in the Messages API and Managed Agents** (AI/Claude tooling) - Reply to a slow tool call with a `tool_result` whose `status` is `"running"`, then send the real result later (Managed Agents: `async_tools: {"type": "enabled"}` at session creation). Released Dec 9.
  - Why it matters: agents no longer block on long-running tools (builds, test suites, remote jobs), so you can design tool-using loops that keep working while slow calls finish.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **MCP tool images (beta)** (AI/Claude tooling) - With the `mcp-client-2026-11-21` beta header, Claude receives images returned by MCP tools; they show up in the `mcp_tool_result` block (Dec 18).
  - Why it matters: MCP servers for screenshots, charts or diagrams can return images directly for the model to inspect.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Rust SDK for the Claude API (public beta)** (AI/Claude tooling) - Install with `cargo add anthropic`. Breaking changes may occur in minor releases until 1.0 (Dec 16).
  - Why it matters: an official SDK for Rust services and CLIs calling Claude.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Code 2.1.349-2.1.353** (AI/Claude tooling) - Opt-in beta for subscribing to events from MCP servers; built-in plugin for searching Claude API docs; default subagent concurrency raised from 20 to 64; `earlier_results` in `claude -p --output-format json`; auto mode now sees your settings' block rules.
  - Why it matters: event-driven MCP and more parallel subagents help with long-running or fan-out agent workflows; the JSON output field helps scripted/headless runs.
  - Link: https://code.claude.com/docs/en/changelog

- **API tracing and OpenTelemetry export out of beta** (AI/Claude tooling) - OTel export is GA (Dec 16), and tracing now covers advisor-tool model calls, Managed Agents compactions, MCP server requests, chat completions and batches (Dec 10-16).
  - Why it matters: lets you observe agent and tool-call latency and cost in your existing observability stack.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Heads-up: TLS certificate change** (AI/Claude tooling) - Claude API, Console and claude.ai certificates are moving to P-384 keys, and the API will eventually require TLS 1.3 (Dec 18).
  - Why it matters: old clients or certificate pinning may break; enable TLS 1.3 and check pins.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- GitHub repos: none included today. Newly trending repos found (several "alternative to OpenAI Skydive" clones with implausibly fast star growth) could not be vetted for safety, so they were skipped.

## 2026-12-18 (AKD)

- **Mistral 5 Nano and Flash previews** (Top pick; model_release; email) - Mistral 5 Flash is an open-weight model at $0.21/$0.60 per million input/output tokens, a cheap option worth benchmarking against your current API model for agent subtasks.
  - Link: https://mistral.ai/news/mistral-5/?utm_source=tldrai
  - Also covered by: [Mistral 5 Nano and Flash, aka the NemoChonks are Here](https://www.youtube.com/watch?v=410sYc5eDY4) (youtube)

- **Release notes: servers, claude-code** (Top pick; agents_mcp_skills; github) - The MCP servers v2.9.0 release includes a security fix and Claude Code v2.1.352 adds per-parameter deny/ask rules for MCP tools, which directly affects how you lock down agent tool calls.
  - MCP servers v2.9.0 fixes one security vulnerability; the notes are truncated, so details are unclear.
  - Claude Code v2.1.352: `/code-review --stack` reviews stacked branches in one run, with `--comment` posting findings to each branch's PR.
  - Claude Code v2.1.352: settings can now set deny or ask rules on a single MCP tool parameter, e.g. `mcp__github__create_pull_request(repo:acme*)`.
  - Claude Code v2.1.352: new `pluginRedirects` managed setting lets organizations move users to a vetted plugin copy.
  - Claude Code v2.1.352: `/diff` gains tabs for all session repositories, including those added with `/add-dir`.
  - Link: https://github.com/modelcontextprotocol/servers/releases
  - Also covered by: [modelcontextprotocol/servers v2.9.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.9.0) (github)
  - Also covered by: [anthropics/claude-code v2.1.352](https://github.com/anthropics/claude-code/releases/tag/v2.1.352) (github)
  - Also covered by: [anthropics/claude-code v2.1.351](https://github.com/anthropics/claude-code/releases/tag/v2.1.351) (github)

- **Announcing TypeScript 7.1** (Top pick; dev_tooling; email) - TypeScript 7.1 adds import-attribute support in ambient module declarations and a new compiler API with sync and Promise clients, so check any build tooling that calls the compiler API before upgradi…
  - Link: https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/?utm_source=tldrdev

- **GPT-Live 1.2 is here** (Top pick; model_release; youtube) - The GPT-Live 1.2 API now accepts live video input alongside audio, so voice agents that see and speak in real time become buildable, though the item is a promotional video with no concrete API detail…
  - Link: https://www.youtube.com/watch?v=gTyzGrtjL8Y
  - Also covered by: [Introducing GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2) (web)
  - Also covered by: [Meet Live Video in ChatGPT Voice](https://www.youtube.com/watch?v=WRarB-E3Yyw) (youtube)

- **Perplexity for Engineering** (Top pick; agents_mcp_skills; email) - Perplexity's new coding agent spans local machines, remote servers, and cloud, which is a direct competitor to Claude Code-style workflows worth evaluating for agent portability.
  - Link: https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering?utm_source=tldrai

- **TanStack Hotkeys 1.0** (Top pick; dev_tooling; email) - TanStack Hotkeys 1.0 fixes keyboard shortcut matching that breaks on non-Latin layouts like Korean, relevant to any React/Vite app you ship with hotkeys.
  - Link: https://tanstack.com/blog/announcing-tanstack-hotkeys-v1?utm_source=tldrdev

- **How we built Intelligent UI in ChatGPT** (Top pick; dev_tooling; web) - Shows how ChatGPT's generative UI works end to end (response format, server-side compiler, client runtime, native renderers), a useful reference for building agent-driven UI in your own React/Vercel…
  - Link: https://openai.com/index/how-we-built-intelligent-ui

- **anthropic just put out a guide on running claude code for hours without it going off the rails it c…** (Top pick; agents_mcp_skills; x) - Anthropic's guide on running Claude Code for hours covers repo setup for trusting long-running sessions, directly relevant to your agentic coding workflow.
  - Link: https://x.com/RoundtableSpace/status/2133845976754594233
  - Also covered by: [As the models get better and sessions run much longer, the way we work with them in Claude Code cha…](https://x.com/ClaudeDevs/status/2133677663692947473) (x)

- **Minico M2 is a 1.7B reasoning model with open weights that runs on a fanless MacBook Air. About 99 …** (Top pick; model_release; x) - An open-weights 1.7B reasoning model running locally on a fanless MacBook Air (about 99 tok/s, 1.10 GB) is a practical option for offline agent experiments, though the claims are unverified.
  - Link: https://x.com/RoundtableSpace/status/2133951674012115093

- **Claude Code on desktop can now answer your messages while it's still working. Ask how it's going or…** (Top pick; dev_tooling; x) - Claude Code desktop can now reply to mid-task messages without interrupting the running task, so you can check progress or queue requests during long runs.
  - Link: https://x.com/ClaudeDevs/status/2133656801111679125

- **What’s new for ChatGPT plugin developers** (Top pick; agents_mcp_skills; youtube) - OpenAI's ChatGPT/Codex plugin platform adds device permissions (camera, mic), a new submission flow with Codex-based validation, and analytics, so plugin builders should check their MCP servers and s…
  - Link: https://www.youtube.com/watch?v=bu_S9DR5cjs

- **web-casa/divemakeup** (Top pick; repo_library; github) - Open-source, ~30 MB Go desktop app with real-time voice, screen annotation, read-only by default, BYOK model support, and MCP, which fits this reader's agent-tooling and MCP interests and is adoptabl…
  - Link: https://github.com/web-casa/divemakeup

- **ftooling/fcode** (Top pick; agents_mcp_skills; github) - A Rust-native coding-agent harness with CLI, TUI, desktop, MCP, and ACP support, plus a built-in /swarm mode, relevant to agentic coding workflows and MCP-based tooling.
  - Link: https://github.com/ftooling/fcode

- **[AINews] Claude Conjectures — up to $100M to test hypotheses from 2.3 million AI-generated leads** (Top pick; research; web) - Anthropic's Claude Conjectures details an 11-week agent pipeline that filtered 2.3M AI-generated biology leads down to 270 for study, with four experimentally validated so far, a useful reference for…
  - Link: https://latent.space/p/ainews-claude-conjectures/

- **A solo dev built a browser in Rust that uses 10x less RAM than Chrome. It's called Obscura, and it'…** (Top pick; repo_library; x) - Obscura is an open-source Rust headless browser claiming about 30 MB RAM, with Puppeteer, Playwright, and MCP support, relevant for agent browsing and sandboxing; claims are unverified.
  - Link: https://x.com/RoundtableSpace/status/2133944123996430552

- **claude can now design a robot for you with these free open source tools text-to-cad: https://t.co/d…** (Top pick; agents_mcp_skills; x) - It is a viral-style roundup, not a confirmed release, but it points to usable MCP servers (FreeCAD, Blender, KiCad) for agent-driven CAD and robotics design, which fits the MCP and agent-tooling inte…
  - Link: https://x.com/RoundtableSpace/status/2133853527344890266

- **We’ve updated FlashProve, our prototype for provable inference—a tool to help verify that a model p…** (Top pick; dev_tooling; x) - FlashProve is Anthropic's prototype for verifying a provider actually runs the claimed model, now up to 30x more efficient, relevant to trust in API-served models.
  - Link: https://x.com/AnthropicAI/status/2133985631860846733

- **yanstd888/awesome-free-ai** (Top pick; repo_library; github) - A daily-checked directory of free AI APIs, coding agents, and GPU credits with stated limits, useful for finding a free backend to test agent or image/video tooling against; it's a 53-star list, so v…
  - Link: https://github.com/yanstd888/awesome-free-ai

- **JoasASantos/artex-arsenal-kit** (Top pick; agents_mcp_skills; github) - This repo bundles skills, MCP presets, and hardening rules plus "stealth profiles" for an agent, which touches agent security and MCP config the reader cares about, but the stealth framing and unclea…
  - Link: https://github.com/JoasASantos/artex-arsenal-kit

- **The Claude Code team uses artifacts to test hypotheses, settle design decisions, track live KPIs, a…** (Top pick; agents_mcp_skills; x) - The Claude Code team shares how they use artifacts for hypothesis testing, live KPI dashboards, and self-updating review queues, which is a concrete workflow to borrow.
  - Link: https://x.com/ClaudeDevs/status/2133640119160598638

- **Salesforce Koa Decisions debuts at #1 on Decision Index** (Notable; model_release; email) - Salesforce's Koa Decisions (Preview) tops the Artificial Analysis Decision Index v2.1 at 81 and is reachable via the Agentforce Labs API, relevant to your Agentforce work.
  - Link: https://artificialanalysis.ai/articles/salesforce-koa-decisions-preview?utm_source=tldrai

- **Muse Ember 1.1** (Notable; model_release; email) - Muse Ember 1.1 accepts text, image, audio, and video in one workflow and can run parallel subtasks like code edits under a larger planner, which is relevant to agent orchestration design.
  - Link: https://dev.meta.ai/models/muse-ember?utm_source=tldrdev

- **SmolSwarm: learning to collaborate through self-distillation** (Notable; agents_mcp_skills; email) - Open recipe from Hugging Face for training multi-agent collaboration via a shared message board, using self-distilled transcripts on Qwen3.5-9B, which is relevant to agent infrastructure but not yet…
  - Link: https://huggingface.co/blog/smolswarm?utm_source=tldrai

- **DeepSeek V4.1 Flash 1214 vs Meta Muse Ember 1.1: Pick Your Poison** (Notable; model_release; youtube) - Compares DeepSeek V4.1 Flash 1214 (open weights, on Hugging Face) against Meta's closed Muse Ember 1.1 on coding and reasoning tests, useful for picking a model for agent and coding workflows.
  - Link: https://www.youtube.com/watch?v=rU0xSQEai6g

- **GitHub is absolutely cooking this week. 5 repos gaining stupid amounts of attention: 01 Orca https:…** (Notable; repo_library; x) - Five trending GitHub repos include Orca for running parallel coding-agent fleets and Hyperframes for generating video with Claude Code or Codex, both directly relevant to your agent and video tooling.
  - Link: https://x.com/RoundtableSpace/status/2133793127739847022

- **The Battle for the Context Layer: Why Databricks Open-Sourced Unity Ontology** (Notable; agents_mcp_skills; web) - Databricks open-sourced Unity Ontology, a data context layer that pairs with its Genie enterprise agent, which is relevant if you build agents over enterprise data.
  - Link: https://latent.space/p/databricks-unity-ontology/

- **Neon vs Opus: measuring what benchmarks can't tell you** (Notable; research; email) - Devin's hands-on tests suggest Gemini 4 Neon may beat Opus 5.5 on scope discipline and progress reporting for agentic coding, while Opus still leads on verification and UI work.
  - Link: https://devin.ai/blog/neon-vs-opus?utm_source=tldrai

- **Odesa-1 Pro just took the #1 spot among open-weight models on Hugging Face's multilingual speech re…** (Notable; model_release; x) - Odesa-1 Pro reportedly tops the open-weight multilingual speech recognition leaderboard on Hugging Face, but the claim comes from a single social post and isn't tied to a technical release.
  - Link: https://x.com/RoundtableSpace/status/2133936574416945270

- **Build a Personal Agent with Exa Search — Jakub Hojsan, Exa** (Notable; agents_mcp_skills; youtube) - A hands-on build of a personal agent using Exa search highlights, Kernel browsers, Mem0 memory and webhook messaging, with a runnable starter repo worth adapting for your own agent experiments.
  - Link: https://www.youtube.com/watch?v=ENfIOhcxbWg

## 2026-12-18

- **Claude Code v2.1.352** (AI/Claude tooling) - Release adds stacked-branch code review, per-parameter MCP permission rules, and a managed plugin-redirect setting.
  - Why it matters: `/code-review --stack` reviews a branch plus the branches it is stacked on (with `--comment`, findings go to each branch's PR). Deny/ask rules can now target a single MCP tool parameter, e.g. `mcp__github__create_pull_request(repo:acme*)`, which tightens agent permissions without blocking the whole tool. Also adds `sandbox.network.allowLocalPorts` (macOS) and a fix for `claude -p` returning only the tail of an answer.
  - Link: https://github.com/anthropics/claude-code/releases

- **Claude Agent SDK for Python v0.2.194** (AI/Claude tooling) - New options for background sub-agents and auto permission mode.
  - Why it matters: `wait_for_background_agents` keeps `receive_response()` reading until background sub-agents finish, so their results are not lost on `disconnect()`. `ask_when_auto_mode_cannot_check` routes tool calls that auto mode cannot safety-check to `can_use_tool` instead of refusing them. Later releases v0.2.198 and v0.2.199 (16-17 Dec) list no notes.
  - Link: https://github.com/anthropics/claude-agent-sdk-python/releases

- **Model Hardware Standard, with Arm and HHMI Janelia** (AI/Claude tooling) - Anthropic post on widening the physical devices AI agents can operate through the standard.
  - Why it matters: Only the one-line summary on Anthropic's news page was read, so details are unverified. Worth a look if you build agents that control hardware.
  - Link: https://www.anthropic.com/news

Skipped: trending repos mksglu/context-mode (Elastic License 2.0, not OSI-approved) and magnitudedev/magnitude (Apache-2.0, but last-commit and contributor history could not be confirmed and it uses a curl-pipe-to-shell installer).

## 2026-12-17 (AKD)

- **Meta's Muse Video 2 and Muse Image 2** (Top pick; model_release; email) - Meta's new Muse Video 2 and Image 2 models add reference-driven video and image generation, relevant to your ComfyUI, HyperFrames, and Remotion tooling, though no API or open weights are mentioned.
  - Link: https://research.meta.ai/blog/muse-video2-and-image2?utm_source=tldrai

- **tokenizers v1.0.0** (Top pick; repo_library; email) - Hugging Face's tokenizers hit v1.0 with up to 50x speedups and a WebAssembly build, but matches prior token IDs in only 99.99% of cases, so check any pipeline that depends on exact tokenization.
  - Link: https://huggingface.co/blog/tokenizers-v1-release?utm_source=tldrai

- **NVIDIA Nemotron 3.5 Decision** (Top pick; model_release; email) - An open 8B model for fast, accurate option-selection inside agents, so it could replace a costlier frontier-model call in routing or tool-choice steps.
  - Link: https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents?utm_source=tldrai
  - Also covered by: [NVIDIA Nemotron 3.5 Decision 8B Locally: Triage, Security and Routing](https://www.youtube.com/watch?v=rARsboue9Js) (youtube)

- **[AINews] Gemini Titanium: frontier blue/red team cybersecurity** (Top pick; model_release; web) - Google's Gemini Titanium is a cybersecurity-specialized model (built with Wiz) for vulnerability discovery, exploitability checks, and patch proposals, relevant to agent security and defensive toolin…
  - Link: https://latent.space/p/ainews-gemini-titanium-frontier-blue-red-team-cybersecurity/
  - Also covered by: [Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/?utm_source=tldrai) (email)

- **Gemini Live 1 and Gemini Live Duplex 1** (Top pick; model_release; email) - Google's Gemini Live Duplex 1 adds simultaneous see-listen-talk real-time voice and video, relevant if you're building voice or multimodal agent interfaces, though it's a consumer-facing model with n…
  - Link: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/?utm_source=tldrai

- **from february 1, google will make ai apps forget what they pull from your gmail and drive after 30 …** (Top pick; agents_mcp_skills; x) - Starting February 1, third-party AI apps lose Gmail and Drive data after 30 days, and agents must use Google's Workspace MCP servers or CLI, with human approval required to send email.
  - Link: https://x.com/RoundtableSpace/status/2133513787919700114

- **How CodeRabbit tested GPT-6.3 Astra on thousands of pull requests** (Top pick; model_release; youtube) - CodeRabbit's replay of thousands of open-source PRs shows GPT-6.3 Astra catching more cross-file bugs with about 20% more review comments and fewer duplicates than the prior model.
  - Link: https://www.youtube.com/watch?v=OdtnEOckO10

- **Letting a coding agent write the code is the easy part. Knowing whether to trust it is where the ti…** (Top pick; repo_library; x) - A free Apache-2.0 guide on verifying agent-written code, with 16 copy-in skills for Claude Code and Codex CLI, directly fits your agentic coding workflow interests.
  - Link: https://x.com/RoundtableSpace/status/2133423190059741190

- **nvidia open sourced a tool that tells you exactly why your ai agent failed autofa reads your agent'…** (Top pick; agents_mcp_skills; x) - NVIDIA's open-source AutoFA reads agent traces, clusters recurring failures, and generates rerunnable checks to verify fixes, useful for debugging agent workflows like yours. Source is a secondhand X…
  - Link: https://x.com/RoundtableSpace/status/2133498687863111832

- **Build a Real-Time AI Avatar with Gemini 4 + LiveKit** (Top pick; model_release; youtube) - This is a sponsored YouTube walkthrough of a real-time camera-and-voice avatar built on LiveKit Agents, with a Gemini Live model and MediaPipe pose mirroring, so it is adoptable as an example archite…
  - Link: https://www.youtube.com/watch?v=-bL153t2U1M

- **ZeeMaicee/project-blueprint** (Top pick; agents_mcp_skills; github) - A portable SKILL.md that works across Claude Code, Codex, Cursor and Copilot, generating AGENTS.md and planning docs before any code is written, so it's adoptable in a day.
  - Link: https://github.com/ZeeMaicee/project-blueprint

- **Voltron just dropped with open weights, and it beats 1.2 on every metric at the same size. >Better …** (Top pick; model_release; x) - A new open-weights model "Voltron" claims gains over its predecessor on coding, instruction following, and math at the same size, but the source is a single unverified social post with no benchmarks…
  - Link: https://x.com/RoundtableSpace/status/2133589285236519230

- **84 Claude Code tips in one free repo, many straight from creator Boris Cherny, each linked to the o…** (Top pick; repo_library; x) - A free repo collecting 84 Claude Code tips, many from its creator Boris Cherny with links to originals, gives a quick reference for workflow tweaks you could adopt this week.
  - Link: https://x.com/RoundtableSpace/status/2133362792480874856

- **A 109M-parameter text model beat Llama-3-70B and Qwen2.5-72B at matching image encoders, in a new L…** (Top pick; research; x) - This is a single-paper claim about a 109M-parameter model outperforming 70B-class models on an alignment test, with no adoption path for the reader's stack, so it is research context rather than some…
  - Link: https://x.com/RoundtableSpace/status/2133392992010744076

- **xuliang2024/lowb** (Top pick; repo_library; github) - It tracks resale prices and uptime for AI subscriptions and API relay stations, which is useful for cheaper Claude or ChatGPT access, but it sits in a gray market, so treat its listings and relay rel…
  - Link: https://github.com/xuliang2024/lowb

- **Mars-CRM-Agent/OpenSkydive** (Top pick; agents_mcp_skills; github) - Gives agents background computer-use control on macOS (and Windows 11 preview) via MCP, which could be adopted quickly for agent automation, though it's a 65-star project whose security and sandboxin…
  - Link: https://github.com/Mars-CRM-Agent/OpenSkydive

- **ThinkFlowLab/openSkydive** (Top pick; repo_library; github) - An open-source, model-agnostic desktop control tool exposed via MCP, useful as a local agent surface you could wire into Claude Code or your own MCP stack, though at 90 stars it's early and its secur…
  - Link: https://github.com/ThinkFlowLab/openSkydive

- **7 free github repos to build and level up your workflows bmad method: AI agents take an idea throug…** (Top pick; repo_library; x) - A roundup of seven free open-source workflow and agent orchestration tools (BMAD, n8n, Activepieces, Windmill, Kestra, Temporal, plus a TypeScript agent-workflow framework), useful as a shortlist to…
  - Link: https://x.com/RoundtableSpace/status/2133333304250192208

- **3d scanning software costs $3,499 a seat. this free open source stack turns a phone video into a cl…** (Top pick; repo_library; x) - A free open-source pipeline (Brush, VGGT, COLMAP, SuGaR, SuperSplat) that turns phone video into a Blender mesh, runnable locally on a MacBook: relevant to a builder with ComfyUI and Remotion tooling…
  - Link: https://x.com/RoundtableSpace/status/2133491138975973845

- **a princeton ai researcher open sourced the writing and figure guides from 10 years of papers two ma…** (Top pick; repo_library; x) - Two markdown writing and figure guides from a Princeton AI researcher's decade of papers, usable as context for an agent before it drafts docs or papers.
  - Link: https://x.com/RoundtableSpace/status/2133521338719453468

- **The Claude API Gets a Rust SDK** (Notable; dev_tooling; email) - Anthropic's official Rust SDK for the Claude API is now in public beta, with typed requests, streaming, and OpenTelemetry tracing, a first-party option if you build Rust-based agent tooling.
  - Link: https://claude.com/changelog/rust-sdk-for-claude-api?utm_source=tldrdev

- **Anthropic rolls out remote browser in Claude** (Notable; dev_tooling; email) - Anthropic's beta remote browser in Claude could let agents drive real web sessions, relevant to agent sandboxing and browser automation work, though the item only summarizes the rollout.
  - Link: https://martinalderson.com/posts/anthropic-has-a-new-remote-browser-in-claude/?utm_source=tldrnewsletter

- **What Building Snyk's Software Factory Taught Us** (Notable; research; email) - Snyk's data shows AI-signed commits failed dependency checks more often (2.7% vs 1.7%) yet ended with the same 30-day revert rate once checks were in place, supporting independent verification of age…
  - Link: https://snyk.io/blog/building-snyk-software-factory-ai-agents/?utm_source=tldrdev

- **Connect plugins with a Claude account** (Notable; agents_mcp_skills; email) - Plugins that support Claude account sign-in can now be authenticated directly with the reader's existing Claude login, which simplifies setup for Claude Code and skills/plugin workflows.
  - Link: https://claude.com/resources/articles/connect-plugins-with-claude-account?utm_source=tldrai

- **Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS** (Notable; agents_mcp_skills; youtube) - A hands-on AWS workshop for building a Kiro Crew app that wraps parallel coding agents in a custom triage-to-review board, with a sample repo you can install and extend this week.
  - Link: https://www.youtube.com/watch?v=5jxA7FRxFso

- **Fish Audio Realtime-1 Mini: Open-Weight Voice Agent That Knows When to Talk** (Notable; model_release; youtube) - Fish Audio's open-weight Realtime1-Mini-ATD model adds automatic turn detection for voice agents, a concrete component you could drop into a voice pipeline on Hugging Face this week.
  - Link: https://www.youtube.com/watch?v=QXVfdW31xPY

- **Qwen4-35B-A3B vs DeepSeek-V4.1-Flash-1214: Hands-On Comparison** (Notable; research; youtube) - Compares Qwen4-35B-A3B and DeepSeek-V4.1-Flash on three hands-on tests, useful for choosing an open-weight model for local or low-cost agent work.
  - Link: https://www.youtube.com/watch?v=uN3W1ZqXeq8

- **Introducing Claude Conjectures** (Notable; research; youtube) - Anthropic released an open catalog of several hundred unverified molecular biology hypotheses generated with Claude, plus up to $100M in grants to test them, which is research news with little direct…
  - Link: https://www.youtube.com/watch?v=1tyywaRhWck

## 2026-12-17

- **Claude Rust SDK (public beta)** (AI/Claude tooling) - Official Rust SDK for the Claude API: `cargo add anthropic` (Dec 16).
  - Why it matters: typed requests, streaming, structured outputs, retries, pagination and OpenTelemetry tracing, with API key, Workload Identity Federation or `ant` CLI profile auth. Useful for Rust services and CLIs. Minor releases may break before 1.0.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **OpenTelemetry export GA plus wider API tracing** (AI/Claude tooling) - The telemetry destinations API no longer needs the `telemetry-destinations-2026-08-11` beta header (Dec 16). Since Dec 15, tracing also covers MCP server calls (`initialize`, `tools/list`, `tools/call`, with a `traceparent` passed to your server) and the OpenAI-compatible `/v1/chat/completions` endpoint.
  - Why it matters: end-to-end traces from API request to your MCP server in your existing observability stack. Compliance activity logs for destinations now keep only scheme, host and port.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Sign in with Claude (beta)** (AI/Claude tooling) - Your connector, app or website can let users sign in with their Claude account (Dec 16). Create a sign-in app in the Console, test with up to 10 users, then publish for review.
  - Why it matters: skips building your own auth for Claude-connected apps and MCP connectors.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Code 2.1.349** (AI/Claude tooling) - Opt-in beta for subscribing to MCP server events (Pro, Max, Ultra), a built-in Claude Platform docs-search plugin, and a default subagent limit raised from 20 to 64 (Dec 16).
  - Why it matters: push-style MCP integrations and heavier parallel subagent runs. Also new: `CLAUDE_CODE_WEB_SEARCH_MODEL`, and sandboxed shells now skip your project aliases at startup, which can break scripts that relied on them. 2.1.350 and 2.1.351 are bug fixes only.
  - Link: https://code.claude.com/docs/en/changelog

No GitHub repos this run: searches returned only older roundups and live dashboards, and I could not verify a new repo against the safety bar.


## 2026-12-16

- **Plugins API out of beta** (AI/Claude tooling) - The Claude Plugins API no longer needs the `ce-plugins-2026-09-01` beta header (Dec 14).
  - Why it matters: you can manage plugins programmatically in production tooling. Requests without the header must send a valid `anthropic-version`. `content_scan.reason` values now use underscores (e.g. `credential_exposure`), so update any code that compares them.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Tracing for advisor-tool calls and Managed Agents compactions** (AI/Claude tooling) - API tracing now covers calls the advisor tool makes to its model, and compactions in Managed Agents sessions (Dec 16).
  - Why it matters: better observability for multi-model agent setups. Compaction model and token usage now sit on the model-request spans, so update queries that read them from the compaction span.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Managed Agents `limited` network sandbox tightened** (AI/Claude tooling) - The Claude API now rejects more calls from `limited`-network cloud sandboxes, such as calls using another organization's API key (Dec 15). The Terraform provider's latest release also has breaking changes: some arguments are now objects, and string values break `terraform plan`.
  - Why it matters: check any agent that calls the API from a sandbox, and pin or review the Terraform provider before upgrading.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Code 2.1.346-2.1.348** (AI/Claude tooling) - Dec 11-15 releases add `/eval-builder` (beta, for testing `/code-review`), `/desktop` to move a session to Claude Desktop, and a refusal to `rm` your home folder or top-level system folders.
  - Why it matters: breaking changes. `CLAUDE_CONFIG_DIR` no longer loads `~/.claude` instructions, `Bash(rm *)` allow rules no longer cover commands run through `xargs`, and TLS rejects CA certificates not marked as CAs. 2.1.348 also fixes HTTP MCP servers losing their tools after a short network loss.
  - Link: https://code.claude.com/docs/en/changelog

No GitHub repos this run: searches returned only older roundups, and I could not verify a new repo's license, activity and history to the safety bar.


## 2026-12-16 (AKD)

- **Release notes: claude-code, anthropic-sdk-python** (Top pick; dev_tooling; github) - Breaking risk: the Python SDK v2.22.0 removes deprecated beta telemetry fields, so code reading `delivery_health` or the delete response `id` will break, while Claude Code adds opt-in MCP event subsc…
  - Claude Code v2.1.349 adds opt-in beta subscriptions to MCP server events, on Pro, Max and Ultra plans.
  - Claude Code v2.1.349 adds a built-in Claude Platform plugin that searches the Claude API docs during interactive sessions.
  - Claude Code v2.1.349 adds `CLAUDE_CODE_WEB_SEARCH_MODEL` to choose the model that runs and summarizes web searches.
  - Claude Code v2.1.348 adds `attachments` to `UserPromptSubmit` hook input, with file paths for attached images.
  - Anthropic Python SDK v2.22.0 removes deprecated beta telemetry destination fields and adds token counting on the Bedrock client.
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [MCP events are now in beta in Claude Code](https://claude.com/changelog/mcp-event-subscriptions-in-claude-code?utm_source=tldrai) (email)
  - Also covered by: [anthropics/claude-code v2.1.350](https://github.com/anthropics/claude-code/releases/tag/v2.1.350) (github)
  - Also covered by: [anthropics/claude-code v2.1.349](https://github.com/anthropics/claude-code/releases/tag/v2.1.349) (github)
  - Also covered by: [anthropics/anthropic-sdk-python v2.22.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.22.0) (github)
  - Also covered by: [anthropics/claude-code v2.1.348](https://github.com/anthropics/claude-code/releases/tag/v2.1.348) (github)

- **GitLab Pushes a Prompt Injection to Every Instance** (Top pick; dev_tooling; email) - GitLab 19.2+ injects a hidden, non-disableable prompt on issue pages that directs AI agents to read files and run its CLI, a security and agent-trust risk to audit before the upgrade.
  - Link: https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/?utm_source=tldrdev

- **Astryx Design System** (Top pick; repo_library; email) - Meta's open-source React 19 design system (200+ components, StyleX, plus an MCP interface) is directly adoptable for React/Vite projects and worth evaluating as an agent-friendly UI toolkit.
  - Link: https://astryx.atmeta.com/?utm_source=tldrdev

- **OpenTelemetry tracing is now generally available on the Claude Platform, including Claude Platform …** (Top pick; dev_tooling; x) - OpenTelemetry tracing is now GA for the Messages API, Managed Agents, and Claude Code, so you can pipe agent traces into your existing monitoring stack.
  - Link: https://x.com/ClaudeDevs/status/2133260745257234890

- **Diffusers.js: Local Image, Video and Music Generation** (Top pick; repo_library; email) - Lets you run image, video, and music generation models locally in JavaScript/TypeScript with your own GPU, no API key, which fits your React/Vite stack.
  - Link: https://huggingface.co/blog/diffusersjs?utm_source=tldrai

- **The Anthropic Rust SDK is now in public beta 🦀 Use the full Messages API and Claude Managed Agents …** (Top pick; dev_tooling; x) - The official Anthropic Rust SDK is now in public beta, covering the full Messages API and Claude Managed Agents, so Rust-based agent tooling can adopt it directly.
  - Link: https://x.com/ClaudeDevs/status/2133275978743087178

- **Sakana Code and Fugu Max v2** (Top pick; model_release; email) - Sakana Code is a new customizable coding agent with a CLI for macOS and Linux, relevant as an alternative to Claude Code for agentic coding workflows.
  - Link: https://sakana.ai/sakana-code-release/?utm_source=tldrai
  - Also covered by: [sakana ai just open sourced its coding agent sakana code is apache 2.0, so it's free to use and mod…](https://x.com/RoundtableSpace/status/2133158949641928859) (x)

- **How Harbor Became the Standard for AI Agent Evals — Alex Shaw, Manifest** (Top pick; research; web) - Harbor is an open-source framework for running isolated, parallel agent evals and verifiers (from the Terminal-Bench team), so it's directly adoptable for testing agents like Claude Code-based workfl…
  - Link: https://latent.space/p/harbor/

- **You can now have a voice conversation with Claude Code! Press the sound wave button and talk throug…** (Top pick; dev_tooling; x) - Claude Code now supports voice input and spoken replies in beta on desktop and web, a new way to drive your sessions hands-free.
  - Link: https://x.com/ClaudeDevs/status/2132951643415367772

- **Broadcast mode is now in beta in the Claude desktop app. It hides sensitive details on screen, like…** (Top pick; dev_tooling; x) - Broadcast mode in the Claude desktop app masks emails, IPs, billing info, and API keys on screen, useful before screen-sharing or streaming work that touches your stack, though it may miss some secre…
  - Link: https://x.com/ClaudeDevs/status/2132911536733602047

- **Our Agents Shipped 6,000 PRs. Now They Build Features — Alex Lebedev, PostHog** (Top pick; agents_mcp_skills; youtube) - Relevant to agent-driven development: PostHog's agents turn product errors and session replays into sandboxed pull requests, with engineering detail on scouts, persistent memory, and rubric-based ben…
  - Link: https://www.youtube.com/watch?v=bQp756z71R0

- **New from the Anthropic Institute: How teams of agents are changing the nature of research at Anthro…** (Top pick; research; x) - Anthropic reports internal agent-team research workflows (up to 10 agents per researcher, 100+ in some teams) and the safety and security tradeoffs that come with them.
  - Link: https://x.com/AnthropicAI/status/2132907661876142081

- **Hill climbing with Claude Code** (Top pick; agents_mcp_skills; youtube) - A practical walkthrough of eval-driven iteration with Claude Code, including a skill for automating eval design and hill climbing, directly useful for anyone building and tuning agentic or LLM apps.
  - Link: https://www.youtube.com/watch?v=rjI-Xieb9v8

- **Someone built a testing toolkit that runs your real code through thousands of orders of user action…** (Top pick; repo_library; x) - A TypeScript/Rust/Swift property-testing toolkit that explores concurrent async orderings and shrinks failures to replayable tokens, with an agent skill for adding the first test.
  - Link: https://x.com/RoundtableSpace/status/2133068352050639105

- **huizhi-ai/AI-IAM** (Top pick; repo_library; github) - Relevant to agent security and MCP work: it adds OIDC/JWT identity, RBAC, and token exchange for AI agents behind an APISIX or MCP gateway, a concrete pattern for governing agent access.
  - Link: https://github.com/huizhi-ai/AI-IAM

- **lymvista/DeskDive** (Top pick; repo_library; github) - A 16 MB open-source Rust desktop screen-capture assistant that plugs any model, including Ollama, into stdio MCP, which is directly relevant to your MCP and local-model interests.
  - Link: https://github.com/lymvista/DeskDive

- **icodehq/icode-dive** (Top pick; repo_library; github) - An open-source, local-first voice and computer-use harness that works across Claude Code, Cursor, Codex and other coding agents, useful for evaluating agent control and sandboxing patterns.
  - Link: https://github.com/icodehq/icode-dive

- **You can now create professional videos using AI and code instead of editing software HyperFrames by…** (Top pick; dev_tooling; x) - HyperFrames is a HeyGen framework that renders videos from HTML, CSS, and JavaScript, so it fits your existing stack and can be driven by your coding agent within a day.
  - Link: https://x.com/RoundtableSpace/status/2133257095701016811

- **Plugins can now offer Claude as a sign up option. If you're building plugins, add support to turn m…** (Top pick; agents_mcp_skills; x) - Anthropic now lets plugins offer Claude as a sign-up option, so plugin builders can add a native onboarding path that converts in-chat suggestions into new users.
  - Link: https://x.com/ClaudeDevs/status/2133242571098869865

- **Google just announced Gemini Titanium, a frontier model built only for cybersecurity. >⁠63.5% on Ex…** (Top pick; model_release; x) - A cybersecurity-only Gemini model claiming strong exploit and patching benchmarks, gated behind vetted access, so it is unlikely to be usable by this reader directly soon.
  - Link: https://x.com/RoundtableSpace/status/2133279746092134649

- **Nanocode 1.0: Frontier Harness for Durable Agents** (Notable; agents_mcp_skills; email) - Nanocode is an open-source cloud agent harness supporting Codex, Claude, and other backends, which could be a low-friction way to run durable agents without building your own runtime.
  - Link: https://www.paradigm.xyz/writing/nanocode?utm_source=tldrnewsletter

- **Opik: Open-Source LLM Observability, Evaluation & AI Agent Tracing** (Notable; repo_library; email) - Opik is an open-source, self-hostable tracing and evaluation tool for LLM apps and agents, directly relevant to checking agent behavior in your Claude-based builds.
  - Link: https://github.com/comet-ml/opik?utm_source=tldrdev

- **A Model Router for Claude Enterprise** (Notable; model_release; email) - Claude Enterprise's new beta Auto router picks Haiku, Sonnet, or Opus per chat, so admins should check whether it changes model selection or cost for their team.
  - Link: https://claude.com/resources/articles/auto-model-router?utm_source=tldrai

- **Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar** (Notable; agents_mcp_skills; youtube) - A hands-on workshop showing an AI verification agent in CI that checks PRs against business-intent rules beyond tests, with a runnable sample repo to try this week.
  - Link: https://www.youtube.com/watch?v=d9EXwn1Eshs

- **Migrating the Messages API from Python to Rust** (Notable; dev_tooling; youtube) - Anthropic's engineers explain how they directed Claude through a large Python-to-Rust rewrite of the Messages API service, a useful case study for agent-driven migrations.
  - Link: https://www.youtube.com/watch?v=fTWF6Z_CdyA

- **delegate-skills** (Notable; agents_mcp_skills; email) - Lets you route refactors and tests to different coding CLIs (e.g. Claude Code plus another agent) with a review gate before commits, which is directly relevant to running multi-agent coding workflows.
  - Link: https://github.com/amElnagdy/delegate-skills?utm_source=tldrdev

- **Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin** (Notable; agents_mcp_skills; youtube) - This talk covers using reconstructed agent session traces to write grounded PR descriptions and review them, with concrete token-cost benchmarks and a tool (Tracetoon) you could try on a repo this we…
  - Link: https://www.youtube.com/watch?v=8DEN90VhnRo

- **EschatiaLabs/localdive** (Notable; repo_library; github) - A free, fully local voice-driven computer-use agent for Mac, Windows, and Linux, usable as a standalone clicker, that could serve as a sandboxed alternative to cloud computer-use APIs.
  - Link: https://github.com/EschatiaLabs/localdive

- **Bookmark this before the free tiers get tighter. 80k stars on this GitHub and almost nobody is talk…** (Notable; repo_library; x) - This item points to a tool that routes Claude Code, Codex, Aider and similar harnesses through free-tier providers, which could matter for cost-conscious agent work, though the "80k stars" and "1.3B…
  - Link: https://x.com/RoundtableSpace/status/2133211798568648927

- **MCP Is Dying? I Tested Code Mode on 100 Websites** (Notable; agents_mcp_skills; youtube) - Benchmarks Cloudflare Code Mode against per-call MCP tool use on 100 sites, finding 87% fewer tokens, which bears directly on how you design MCP server tool surfaces.
  - Link: https://www.youtube.com/watch?v=ykQb9WTPWgw

## 2026-12-15

- **Async tools for the Messages API and Managed Agents** (AI/Claude tooling) - Your app can tell Claude a tool is still running and deliver the result later, while Claude keeps working on other things. Marked generally available (Dec 9).
  - Why it matters: long-running tools (builds, test suites, slow external APIs) no longer block an agent turn, so you can build agents that overlap slow work.
  - Link: https://claude.com/changelog

- **Claude Code 2.1.345-2.1.347** (AI/Claude tooling) - Recent releases (Dec 10-14) add workflow resume, MCP result handling and an auto-mode allow prompt.
  - Why it matters: `/workflows` can resume failed or stopped runs without rerunning finished agents (`p`). Background MCP results over 50,000 characters are saved to a file, and a tool can raise the limit with `anthropic/maxResultSizeChars`. When auto mode blocks an action, `ctrl+x y` always allows it and `ctrl+x o` allows it once. Breaking changes: with `CLAUDE_CONFIG_DIR` set, `~/.claude` instructions no longer load, and on Linux the sandbox now uses the system `bwrap` and `socat`.
  - Link: https://code.claude.com/docs/en/changelog

- **HyperFrames (heygen-com/hyperframes)** (GitHub repo) - HeyGen's open-source framework that renders HTML/CSS/JS and media to MP4. It works with coding agents such as Claude Code, Codex and Cursor.
  - Why it matters: agents can produce video from code they already know how to write. Install it as an agent skill with `npx skills add heygen-com/hyperframes`, or use the CLI (`npx hyperframes init`). It needs Node 22.19+ and FFmpeg.
  - Link: https://github.com/heygen-com/hyperframes
  - Safety note: Apache 2.0 license, about 106k stars and 9,223 commits on `main`. I could not see the last commit date or the contributor list on the page. Review the skill install before running it.

## 2026-12-15 (AKD)

- **Release notes: anthropic-sdk-python, claude-code** (Top pick; dev_tooling; github) - The anthropic-sdk-python v2.21.0 release changes delete response fields and deprecates `id` plus webhook `data.id` and drops a beta header, so existing SDK callers may need code updates.
  - The Anthropic Python SDK's beta plugins methods no longer send the ce-plugins-2026-09-01 beta header, since plugins are now GA.
  - The SDK adds named resource IDs like session_id to webhook event data and deprecates data.id.
  - Delete responses gain skill_id and message_batch_id fields, and their id field is deprecated.
  - Claude Code adds /eval-builder (beta on paid plans) to test /code-review against past PRs and judge REVIEW.md changes.
  - Claude Code adds a guard refusing rm on the home folder, whole disk, or top-level system folders, even in scripts.
  - Link: https://github.com/anthropics/anthropic-sdk-python/releases
  - Also covered by: [anthropics/anthropic-sdk-python v2.21.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0) (github)
  - Also covered by: [anthropics/claude-code v2.1.347](https://github.com/anthropics/claude-code/releases/tag/v2.1.347) (github)

- **OpenAI Releases GPT-6.3 Astra** (Top pick; model_release; email) - GPT-6.3 Astra keeps the same API price with 25% faster responses and a new persistent mode for longer requests in the Responses API and Codex, so test it against your current model-pinned calls.
  - Link: https://www.wsj.com/tech/ai/openai-releases-new-gpt-6-3-astra-ai-model-amid-year-end-revenue-push-02b055e9?st=FSKTUw&reflink=desktopwebshare_permalink&utm_source=tldrnewsletter

- **[AINews] OpenAI’s Skydive makes for 10x-26x faster Realtime Computer Use** (Top pick; model_release; web) - OpenAI's Skydive streams the live desktop and voice into the model instead of screenshot round-trips, cutting computer-use latency 10x-26x on Mac, which matters if you build on Codex or the Realtime…
  - Link: https://latent.space/p/ainews-template-substack-style-6ccd999f58f86e89/
  - Also covered by: [Meet Skydive in ChatGPT](https://www.youtube.com/watch?v=PTuBIC_1tmc) (youtube)
  - Also covered by: [Introducing Skydive in ChatGPT: Use your computer at the speed of thought](https://www.youtube.com/watch?v=suIHOhNhgao) (youtube)
  - Also covered by: [Meet Skydive](https://openai.com/index/meet-skydive) (web)

- **The Whale Is Back Before Year End: DeepSeek V4.1 Flash 1214 Tested** (Top pick; model_release; youtube) - A video test of DeepSeek-V4.1-Flash-1214 with coding and computer-use benchmarks, relevant as a possible cheap model option for agent work.
  - Link: https://www.youtube.com/watch?v=Q0V64fmXilI
  - Also covered by: [JUST IN: DeepSeek just dropped V4.1-Flash-1214, and it's punching at open models several times its …](https://x.com/RoundtableSpace/status/2132502120956076370) (x)

- **Introducing Clef 2 on Workers AI** (Top pick; model_release; email) - Clef 2 is open-weight under Apache 2.0 and runs on Workers AI, so the reader can self-host or call it cheaply, but it lacks audio and video, limiting multimodal agent use.
  - Link: https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/?utm_source=tldrai

- **Three weeks before launch, Claude Docs was a proof of concept on a single node. Six days after, peo…** (Top pick; dev_tooling; x) - Anthropic's Claude Docs went from a single-node proof of concept to over 4.6M docs in six days, with a write-up on how it was built and how to run your own.
  - Link: https://x.com/ClaudeDevs/status/2132616929240309832

- **Editing video usually means a timeline editor and hours of manual work. HyperFrames, HeyGen's open-…** (Top pick; repo_library; x) - HyperFrames is an Apache 2.0 HTML-to-MP4 video framework that installs as a Claude Code skill (`npx skills add heygen-com/hyperframes`), which fits your ComfyUI/Remotion video tooling and offers a qu…
  - Link: https://x.com/RoundtableSpace/status/2132660665970294812
  - Also covered by: [the open source tool that makes faceless short videos from one keyword script, footage, voiceover, …](https://x.com/RoundtableSpace/status/2132751262664036394) (x)

- **We're making it easier to build your own code review evals. /eval-builder in Claude Code turns your…** (Top pick; dev_tooling; x) - The /eval-builder command in Claude Code turns your past PRs with known bugs into a benchmark for /code-review, letting you measure what it catches and misses.
  - Link: https://x.com/ClaudeDevs/status/2132635379463537078

- **Inkling 2 Mini Base** (Top pick; model_release; email) - Open-weight base checkpoint of Inkling 2 Mini (pre-post-training) on Hugging Face and Tinker, useful for alignment and fine-tuning experiments on a model you could run locally or adapt yourself.
  - Link: https://thinkingmachines.ai/news/inkling-2-mini-base/?utm_source=tldrai

- **Auto-compact now starts in the background in local Claude Code sessions, so you wait a lot less. Cl…** (Top pick; dev_tooling; x) - Claude Code's auto-compact now runs in the background in local sessions, cutting wait time, but may use slightly more plan usage; it can be disabled in /config.
  - Link: https://x.com/ClaudeDevs/status/2132513194094846332

- **tui: TypeScript terminal app library** (Top pick; repo_library; email) - It's an experimental Vercel Labs TypeScript library for building terminal apps that compile to native executables and expose controls to agents via MCP, relevant to your Vite/TypeScript work and agen…
  - Link: https://tui-sdk.dev/?utm_source=tldrdev

- **Hermes Agent from Nous Research writes its own skills from the tasks it completes and keeps memory …** (Top pick; agents_mcp_skills; x) - Open-source MIT agent that auto-generates skills and persistent memory across sessions, reachable via terminal or messaging apps; self-improvement claims are unverified, so test before adopting.
  - Link: https://x.com/RoundtableSpace/status/2132683314922156323

- **Coding agents fill their context with junk: long logs, huge command output, whole files they barely…** (Top pick; agents_mcp_skills; x) - A local plugin that sandboxes tool output into SQLite so coding agents pull only the slice they need, a directly adoptable context-saving tool for Claude Code, though the 99% figure is self-reported…
  - Link: https://x.com/RoundtableSpace/status/2132615367130554475

- **Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition** (Top pick; agents_mcp_skills; youtube) - A talk showing how a Devin agent runs inside Slack for triage, PR review, and coordination, which is a concrete workflow you could copy this week via Devin's Slack integration.
  - Link: https://www.youtube.com/watch?v=G5HSZdJKzCQ

- **Run Claude Code and Codex on models from 61 providers, including free and local ones, with this ind…** (Top pick; repo_library; x) - An open-source router that lets Claude Code and Codex run on 61 providers, including free and local models, which could cut costs or enable offline use with a quick config change.
  - Link: https://x.com/RoundtableSpace/status/2132653115933364698

- **walidboulanouar/freefall** (Top pick; repo_library; github) - Relevant to the reader's interest in agent infrastructure: an open-source macOS voice and screen agent that works with any model, a possible alternative to closed desktop-agent tools, though it's a c…
  - Link: https://github.com/walidboulanouar/freefall

- **sunnyhuihui/jarvis** (Top pick; repo_library; github) - It gives Claude and Codex a shared, local-first Markdown memory over MCP, directly relevant to your MCP and agent-context workflow, though it is only 53 stars.
  - Link: https://github.com/sunnyhuihui/jarvis

- **Don't guess which AI model your PC can run. llmfit checks your hardware and tells you, and it can n…** (Top pick; repo_library; x) - Useful for an AI builder running local models: llmfit inspects your hardware and reports which models fit, and now plans multi-GPU clusters, though it's a single tweet with no independent verificatio…
  - Link: https://x.com/RoundtableSpace/status/2132630466415009798

- **Brazil's Nubank will provide an MCP server for AI agents** (Top pick; agents_mcp_skills; web) - Nubank is publishing a production MCP server for AI agents, a concrete example of a major bank exposing real financial APIs to agents that you could study or integrate with.
  - Link: https://nu-mcp.nubank.com.br/?lang=en

- **zeeekh35k/ai-trading-agent** (Top pick; repo_library; github) - It exposes an MCP server for Claude Code, Cursor, and Codex, so it's a concrete trading-agent pattern you could wire into Claude Code, though it's a finance tool with unclear reliability.
  - Link: https://github.com/zeeekh35k/ai-trading-agent

- **Agnes Harness open-source agent runtime** (Notable; agents_mcp_skills; email) - An open-source agent runtime that packages workflows, tools, and model adapters as plugins with traceable sessions, relevant to your Claude Agent SDK and MCP plugin work.
  - Link: https://github.com/AgnesAI-Labs/agnes-harness?utm_source=tldrdev

- **GPT-6.3 Astra for video and 3D modeling** (Notable; model_release; email) - It's a model-capability note for video and 3D generation, but the cited results (a C++ animation engine and a partially modeled parrot) show it is still unreliable for production use.
  - Link: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/?utm_source=tldrdev

- **Miro removes 12-year-old Angular.js legacy in 30 working days** (Notable; agents_mcp_skills; email) - Shows a real large-scale legacy migration done with coding agents in 30 working days, using CI guardrails and feature flags, a concrete playbook for agent-driven refactors.
  - Link: https://miro.com/articles/engineering/how-miro-got-rid-of-angular-in-thirty-working-days/?utm_source=tldrdev

- **Beyond tokens per second: Qwen4-35B-A3B on a GB10** (Notable; research; email) - Benchmarks a 35B MoE model (3B active) against a dense 27B on long-context coding and agent tasks on a GB10, useful for choosing a local model for Claude Code-style workflows.
  - Link: https://runtimenotes.com/blog/beyond-tokens-per-second-qwen4-35b-a3b-on-a-gb10/?utm_source=tldrai

- **Introducing widgets on iOS** (Notable; dev_tooling; youtube) - Claude can now generate custom iOS and Android home screen widgets from a plain-language description, with optional live data from connected apps, now in beta.
  - Link: https://www.youtube.com/watch?v=Vyf_xvsn4Os
  - Also covered by: [Introducing widgets on Android](https://www.youtube.com/watch?v=_T-8fcJO9K8) (youtube)

- **Multiplayer Software Factories — Patrick Debois, Tessl** (Notable; agents_mcp_skills; youtube) - This talk tackles how coordination breaks down once every teammate runs coding agents against one main branch and one backlog, which is directly relevant to adopting agentic coding tools on a team.
  - Link: https://www.youtube.com/watch?v=jff02Et8VvA

- **your own chatgpt, running on your computer, for free open webui works with ollama and any openai-co…** (Notable; repo_library; x) - Open WebUI, a self-hosted ChatGPT-style frontend that works with Ollama and any OpenAI-compatible API, is a low-effort way to run local models alongside your existing API setup.
  - Link: https://x.com/RoundtableSpace/status/2132789012343538018

## 2026-12-14

- **Claude Code 2.1.341-2.1.346** (AI/Claude tooling) - Recent releases add a `customHeadersHelper` setting, `/workflows` resume for failed or stopped runs, a `sandbox.allowNewRepositories` option on macOS, richer OpenTelemetry spans, and Workforce Identity / Entra ID `/login`.
  - Why it matters: `customHeadersHelper` suits gateways that need short-lived tokens. Sandboxed commands no longer read saved SSH/cloud logins by default. Resuming workflows skips agents that already finished.
  - Link: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
  - Note: the changelog gives no release dates, so I could not confirm these landed in the last 48 hours.

- **nanolize** (GitHub repo) - NVlabs tool that uses a coding agent to rewrite a repo into a smaller "nano" version that keeps the behaviors you pick, to cut agent token costs.
  - Why it matters: it could shrink a large dependency or codebase so an agent can hold it in context.
  - Link: https://github.com/NVlabs/nanolize
  - Safety note: Apache-2.0, NVlabs org, about 1.2k stars, 68 commits. Created 2026-12-04, pushed 2026-12-14. Installs via uv/pipx and adds plugins for Claude Code, Codex and Gemini. It needs an already logged-in coding agent but requests no credentials. Review the install commands before running them. I could not check the contributor count.

- **Open Factory Spec** (GitHub repo) - Warp's v0.1 declarative spec for defining "software factories" (workers, runners, blueprints, automations, skills, evals) as Markdown and YAML.
  - Why it matters: it is a portable format for describing agent pipelines in a repo instead of tool-specific configuration.
  - Link: https://github.com/warpdotdev/open-factory-spec
  - Safety note: MIT, Warp org, about 1.3k stars, 86 forks. Docs and schemas only, with no install scripts or credential requests. The repo is new (2 commits, created 2026-12-09), so the spec may change.

## 2026-12-14 (AKD)

- **Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks** (Top pick; agents_mcp_skills; youtube) - This is directly adoptable for a Claude Code and GitHub Actions workflow: it shows how to turn automated PR review findings into bounded, tested repairs with sandboxing and tool policies, with a publ…
  - Link: https://www.youtube.com/watch?v=TqWEJhxcWzk

- **Qwen-SVG: The AI That Writes Pictures and Sound as Code** (Top pick; model_release; youtube) - Qwen-SVG outputs images, animations, text, and audio as editable code, but it isn't publicly downloadable yet, so the author tested only the published files and paper.
  - Link: https://www.youtube.com/watch?v=v9Klolxy6jM

- **GeminiDock turns the macOS Gemini app into a background CLI and MCP sub-agent for Codex, Claude Cod…** (Top pick; agents_mcp_skills; x) - GeminiDock exposes the macOS Gemini app as an MCP sub-agent for Claude Code, Codex, and Cursor via accessibility APIs, which is adoptable now but fragile since it drives a GUI rather than an API.
  - Link: https://x.com/RoundtableSpace/status/2132313379221930453

- **Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten** (Notable; agents_mcp_skills; youtube) - Shows how to keep a familiar coding harness while running open models on vLLM's Agentic API, which handles conversation state, tool execution, and compaction server-side.
  - Link: https://www.youtube.com/watch?v=8qaJcrhTraA

- **Google's MedGemma 2 Locally: Can You Trust Medical AI?** (Notable; model_release; youtube) - A hands-on local test of Google's MedGemma 2 medical model, a possible self-hosted option for medical text and image tasks, though it is a video demo rather than release docs.
  - Link: https://www.youtube.com/watch?v=jva_P4ZRe5E

- **Qwen4 35B A3B: Same Size, 42% Less Drift with oQh** (Notable; model_release; youtube) - A quantized Qwen4 35B A3B variant claiming 42% less drift from the original at the same file size, relevant if you run local open-weight models, though the claim is from a sponsored video and should…
  - Link: https://www.youtube.com/watch?v=H24MfKHO8Mg

- **Cohere Transcribe 2 Runs Locally: 14 Languages Tested** (Notable; model_release; youtube) - Cohere Transcribe 2 is a local, vLLM-servable speech-to-text model covering 14 languages, a candidate for a self-hosted transcription step in agent pipelines.
  - Link: https://www.youtube.com/watch?v=Psm6_pQxL-I

## 2026-12-13

- **Claude Code 2.1.345 / 2.1.346** (AI/Claude tooling) - Dec 10-11 releases: resume failed/stopped workflows with `p` in `/workflows` (finished agents don't rerun), `sandbox.allowNewRepositories` on macOS, richer OpenTelemetry spans (error type, tool names, optional system prompts), Workforce Identity (Vertex AI) and Entra ID (Foundry) `/login`.
  - Why it matters: resumable workflows save tokens on long multi-agent runs; better OTel spans make agent runs observable in existing dashboards. Note failed turns now carry an error status, so check alerts.
  - Link: https://code.claude.com/docs/en/changelog

- **Async tools in the Messages API + Managed Agents permission policies** (AI/Claude tooling) - Dec 9 platform release: `tool_result` with `status: "running"` lets a tool return before work finishes; custom tools in Managed Agents get `auto` / `always_ask` permission policies.
  - Why it matters: long-running tools (builds, deploys, scrapes) no longer have to block a turn or be hacked around with polling prompts; `always_ask` gives human-in-the-loop gating per tool.
  - Link: https://platform.claude.com/docs/en/release-notes/overview

- **Claude Managed Agents on Amazon Bedrock (beta) + Terraform provider (beta)** (AI/Claude tooling) - Dec 1 and Dec 3 platform notes: Managed Agents available on Bedrock; a Terraform provider manages Claude Platform and Managed Agents resources as code.
  - Why it matters: lets teams on AWS run server-hosted agents under existing cloud governance, and version-control agent/workspace config alongside infrastructure.
  - Link: https://platform.claude.com/docs/en/release-notes/overview

- **cloudflare/security-audit-skill** (GitHub repo) - Coding-agent skill that runs a multi-phase security audit of a codebase (and CI change review), optionally reproducing findings in a sandbox; trending on GitHub today.
  - Why it matters: drop it into Claude Code as a skill to get a structured audit pass before shipping agent-written code. Findings are model-generated leads and need human confirmation.
  - Link: https://github.com/cloudflare/security-audit-skill
  - Safety note: MIT license; published by Cloudflare (reputable org); install is git clone + copy into the skills dir (it `rm -rf`s an existing installed copy of the skill); no credential requests described. I could not read the last-commit date or an exact star count from the page (the page showed a suspiciously large number), so verify before relying on it.

- **llmfit** (GitHub repo) - Rust tool that detects your CPU/RAM/GPU/VRAM and recommends which open-weight LLMs will actually run well, with TUI, web dashboard and REST API.
  - Why it matters: handy when picking local models for offline/privacy-sensitive agent steps or CI, instead of trial and error.
  - Link: https://github.com/AlexsJones/llmfit
  - Safety note: MIT license; ~40k stars, 1.4k+ commits; quick-install is `curl | sh` (downloads a release binary) - prefer Homebrew/Docker or inspect `install.sh` first. Last-commit date not visible on the page.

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

