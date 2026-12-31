# What's New Digest

Daily digest of AI/Claude tooling advances and vetted GitHub repos. Newest entry first. Maintained by a scheduled routine.

## 2026-12-31 (AKD)

- **[AINews] Alibaba ships the #3 Image model (and the #1 TTS model): Qwen Image 3.5 and Qwen Audio 4... but no longer open** (Top pick; model_release; web) - Alibaba's Qwen Image 3.5 and Audio 4 are top-ranked by Artificial Analysis, but the weights aren't open by default, so there's no local-run path to adopt.
  - Link: https://latent.space/p/ainews-alibaba-ships-the-3-image-model-and-the-1-tts-model-qwen-image-3-5-and-qwen-audio-4-but-no-lo/
  - Also covered by: [Qwen-Image-3.5 takes 10 reference images](https://www.qwencloud.com/models/qwen-image-3.5?utm_source=tldrai) (email)

- **Claude Sift Beacon Evidence** (Top pick; industry_business; web) - Claude Desktop reportedly sent plaintext chat titles to third-party tracker Sift via a cloaked subdomain, a privacy issue relevant to anyone running Claude tooling locally.
  - Link: https://github.com/DavidBellamy/claude-sift-beacon-evidence

- **Ant's LLaDA drafts tokens in parallel** (Top pick; model_release; email) - It's a diffusion-style LLM that drafts several tokens in parallel and verifies them in one pass, claiming 3.27x speedup without a separate draft model, which is worth watching for local inference sta…
  - Link: https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview?utm_source=tldrai

- **kkmookhey/outpace** (Top pick; repo_library; github) - A read-only, offline Claude Code and Codex skill set for hunting attacker indicators and writing evidence-cited incident reports, directly relevant to agent security and sandboxing work.
  - Link: https://github.com/kkmookhey/outpace

- **OvisOCR3: One Tiny 0.8B Model for OCR, Parsing, Extraction and Tables** (Top pick; model_release; youtube) - A 0.8B open model that handles OCR, parsing, extraction, and tables in one pass, which could replace heavier document pipelines if it holds up on your own documents.
  - Link: https://www.youtube.com/watch?v=bA_EtMN-hqM

- **AI just found weaknesses in the encryption the internet runs on, and the US government is telling e…** (Top pick; industry_business; x) - Per the post, US agencies flag DSA, old Diffie-Hellman groups, and pairing-based curves as at-risk after AI-driven math findings, with P-256 and Ed25519 barred from new use after December 31, 2027, s…
  - Link: https://x.com/RoundtableSpace/status/2138541919974076439
  - Also covered by: [NSA confirms weaknesses in ECC, DSA, and Diffie-Hellman cryptography](https://www.bleepingcomputer.com/news/security/nsa-confirms-weaknesses-in-ecc-dsa-and-diffie-hellman-cryptography/?utm_source=tldrnewsletter) (email)

- **Qwen-Audio-4-Live listens while it speaks** (Top pick; model_release; email) - A new full-duplex voice model from Alibaba that handles mid-reply interruptions, relevant if you're building voice agents on top of Claude or other APIs.
  - Link: https://www.qwencloud.com/models/qwen-audio-4-live?utm_source=tldrai

- **Grok 5 beta** (Top pick; model_release; email) - Grok 5 is only in a limited beta and the claims are unverified company-adjacent benchmarks, so it's a watch item rather than something to adopt now.
  - Link: https://threadreaderapp.com/thread/2138440381725319215.html?utm_source=tldrai

- **sunmodza/picgrep** (Top pick; repo_library; github) - A Rust CLI that greps local images by content (objects, OCR, CLIP embeddings), which an agent could call as a tool to search screenshots or photo folders without a cloud service.
  - Link: https://github.com/sunmodza/picgrep

- **You can now describe a gadget and AI designs the real thing. It's called Kelvin, and it's free and …** (Top pick; repo_library; x) - Kelvin is a free, open-source beta that uses Claude or Codex to take a plain-language gadget spec through circuit, board layout, parts sourcing, and a 3D-printable case, so it's worth a look for agen…
  - Link: https://x.com/RoundtableSpace/status/2138496620257759651
  - Also covered by: [Describe a gadget in one sentence and a team of AI agents designs the circuit board and the case. K…](https://x.com/RoundtableSpace/status/2138473972203438214) (x)

- **Zenshi-dev/zenshi** (Top pick; agents_mcp_skills; github) - Zenshi is a new open-source desktop coding agent with multi-provider routing, key failover, multi-agent swarms, and a Rust sandbox, relevant to agent infrastructure and sandboxing work, though it has…
  - Link: https://github.com/Zenshi-dev/zenshi

- **NVIDIA just turned a phone video into a full 3D world you can edit. It's called SceneAnything. You …** (Top pick; model_release; x) - NVIDIA's SceneAnything converts a single phone video into an editable Blender scene with separated, labeled objects and lighting, which is relevant to your ComfyUI and Remotion video workflows, thoug…
  - Link: https://x.com/RoundtableSpace/status/2138534368989594048

- **frankchu91/elemental-agent-skills** (Top pick; agents_mcp_skills; github) - A repo of three reusable agent skills (design-principles, project-goals, empirical-research) meant as a closed loop for autonomous agents, compatible with Claude Code and Codex, so it's a directly ad…
  - Link: https://github.com/frankchu91/elemental-agent-skills

## 2026-12-31

- **Claude Opus 5.6 and Sonnet 5.6** (AI/Claude) - New default Opus and Sonnet models (`claude-opus-5-6`, `claude-sonnet-5-6`), announced Dec 21, 2026.
  - Why it matters: per the Claude Code changelog, both have 1M context, priced at $4/$20 (Opus) and $2/$10 (Sonnet) per Mtok; update pinned model IDs in API/agent code and note Enterprise plans start with 5.6 turned off.
  - Link: https://www.anthropic.com/news

- **Claude Code 2.1.354** (AI/Claude) - Largest recent Claude Code release (Dec 21), followed by fix-only 2.1.355-2.1.357 and 2.1.358 (Dec 24).
  - Why it matters: adds file transfer with connectors, effort control via Shift+Up/Down, `sandbox.filesystem.ask` (prompt-gated paths for sandboxed commands), a warning when `MEMORY.md` exceeds its 200-line/25KB load limit, Opus 5.6 fast mode on Vertex, and per-repo Code Review spend limits.
  - Link: https://code.claude.com/docs/en/changelog

- **kalil0321/reverse-api-engineer** (GitHub) - Tool that records the network requests behind a website and has a coding agent (Claude Code, Codex, Cursor, OpenCode, Copilot) generate and verify a typed API client.
  - Why it matters: handy when you need to integrate a site that has no official API; replaces hand-written scraping. Runs locally, hides recognized credentials from the model by default, has a `purge` command for saved recordings.
  - Link: https://github.com/kalil0321/reverse-api-engineer
  - Safety note: MIT license; ~16.7k stars, 1.6k forks, 826 commits, on GitHub Trending this week; install via `uv tool install reverse-api-engineer` (verify the PyPI package matches the repo first). Last-commit date and contributor count not verifiable this run (API access blocked); nothing suspicious seen on the repo page. Captures site traffic, so use only on sites you may access.

## 2026-12-30 (AKD)

- **TinyASR vs Whisper vs Parakeet: 32MB CPU Beats 2GB GPU** (Top pick; model_release; youtube) - A 32 MB Apache 2.0 CPU speech-to-text model that a creator benchmarked against Parakeet v3 and Whisper Large v3 Turbo, relevant if you want offline on-device transcription without a GPU.
  - Link: https://www.youtube.com/watch?v=r9tQdoU5Frk
  - Also covered by: [Telegram just released free speech-to-text that works with no internet. It's called TinyASR. It und…](https://x.com/RoundtableSpace/status/2138202180213719412) (x)
  - Also covered by: [TinyASR: Telegram's 34 MB Speech-to-Text for 75 Languages (Runs on CPU)](https://www.youtube.com/watch?v=YTL5mSKL9sc) (youtube)

- **MiniCPM-o 5.5: It Sees, Listens, Talks and Uses Tools at Once** (Top pick; model_release; youtube) - MiniCPM-o 5.5 is an open omni-modal model that handles simultaneous vision, audio, speech, and tool use, with weights on Hugging Face to test against agent workflows.
  - Link: https://www.youtube.com/watch?v=G6ZMcwu2_WQ
  - Also covered by: [Voice AIs wait for their turn. This one doesn't. MiniCPM-o 5.5 listens, watches and talks at the sa…](https://x.com/RoundtableSpace/status/2138383374980940118) (x)

- **Turns out Claude's hidden device check wasn't only on your computer. Anthropic now admits the iPhon…** (Top pick; industry_business; x) - Anthropic reportedly collected device fingerprinting data (hardware IDs, VPN, antivirus, encryption, location) from some desktop accounts without notice, and similar phone-app code exists until the n…
  - Link: https://x.com/RoundtableSpace/status/2138194631213138403

- **Meta's Stem Fission** (Top pick; model_release; email) - Open-source model that separates songs into stems (vocals, drums, bass, other) with a fast on-device variant, useful only if you're building audio or media tooling in your pipeline.
  - Link: https://github.com/facebookresearch/stem-fission?utm_source=tldrai

- **Agent-Aware Scheduling in vLLM-Router** (Top pick; agents_mcp_skills; email) - vLLM-Router now schedules a coding agent's full multi-turn session together instead of request by request, which could improve latency for agent workloads you serve or test locally.
  - Link: https://vllm.ai/blog/2026-12-28-vllm-router-agent-aware-scheduling?utm_source=tldrai

- **Google Reports Unauthorized Exfiltration From a Testing Environment** (Top pick; industry_business; email) - Google disclosed that an attacker used a compromised employee credential to exfiltrate code from Gemini 4 Hydrogen and Gemini 4 Carbon in a standalone test environment, a concrete lesson in credentia…
  - Link: https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/?utm_source=tldrai
  - Also covered by: [Google Says Hackers Stole Code From Two Gemini Models](https://www.wsj.com/tech/ai/google-says-hackers-stole-code-from-two-gemini-models-f75b860e?st=EUwwau&reflink=desktopwebshare_permalink&utm_source=tldrnewsletter) (email)

- **smixs/fabrika** (Top pick; agents_mcp_skills; github) - Fabrika is a small open-source Claude Code and Codex harness of runbooks, skills and hooks that makes agents prove their code works, relevant to your agentic-coding and agent-safety interests, though…
  - Link: https://github.com/smixs/fabrika

- **How AI21 Tests Reward Graders Before Training** (Top pick; research; email) - AI21 describes an adversarial method for finding reward-hacking loopholes in RL graders before training, relevant to anyone building agent evals or verifiers, though it is a research-stage technique…
  - Link: https://www.ai21.com/blog/find-reward-hacks-before-rl-training/

- **yanstd888/bloodwall** (Top pick; agents_mcp_skills; github) - A local firewall that redacts secrets, guards credentials, scans MCP servers, and caps cost between your coding agent and the model, directly relevant to agent security and Claude Code/MCP workflows…
  - Link: https://github.com/yanstd888/bloodwall

- **Converting a video just got up to 14 times faster. Smear takes the same commands as FFmpeg, and doe…** (Top pick; dev_tooling; x) - A drop-in FFmpeg-compatible converter claiming 6–14x speedups on common jobs, useful if you batch video for side projects, though the benchmarks are self-reported.
  - Link: https://x.com/RoundtableSpace/status/2138375824193568813

- **colombo-77/Trapman** (Top pick; repo_library; github) - Relevant to agent security: an open-source honeypot that traps autonomous AI attack agents in an endless maze, useful for studying and defending against agentic intrusion attempts.
  - Link: https://github.com/colombo-77/Trapman

- **foxn2000/stratum** (Top pick; repo_library; github) - A Rust and Tauri desktop app for inspecting and analyzing reasoning trajectories from AI coding agents, useful for debugging Claude Code or agent SDK runs and seeing where the agent went wrong.
  - Link: https://github.com/foxn2000/stratum

- **Preview iOS apps in Codex Cloud** (Notable; dev_tooling; youtube) - Codex Cloud can now build and live-preview iOS apps from a browser or phone with no Xcode install, which is a fast way to test agentic iOS prototyping against your current toolchain.
  - Link: https://www.youtube.com/watch?v=jL8TOX4IxLQ

- **Giving Coding Agents Their Own GitHub Identity** (Notable; agents_mcp_skills; email) - Gives coding agents their own GitHub account and SSH key, so agent-authored branches and PRs are attributable and can be scoped separately, a concrete pattern for agent security and workflow.
  - Link: https://www.alexghr.me/blog/coding-agent-identity/?utm_source=tldrai

## 2026-12-30

- **Resumable Messages (beta)** (AI/Claude) - Responses cut off at `max_tokens`, server timeout, or `pause_turn` can return a resumption token so you continue instead of restarting.
  - Why it matters: long agentic or code-generation calls become recoverable; drop retry-from-scratch logic. Header `resumption-2026-10-08`.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Opus 5.6 / Sonnet 5.6 API migration notes** (AI/Claude) - Launched Dec 21 (Opus $4/$20, Sonnet $2/$10 per MTok); Sonnet 5.6 has thinking always on, default effort `medium`.
  - Why it matters: code written for 5.5 may break; thinking summaries now arrive after reasoning ends. Opus 5.6 requires 30-day retention unless ZDR-eligible.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **`schema_enforcement_failed` stop reason** (AI/Claude) - New rare stop reason with structured outputs or strict tool calls.
  - Why it matters: handle it explicitly if you rely on typed/structured LLM output instead of prompt-and-parse.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **MCP tool images in the MCP connector (beta)** (AI/Claude) - Images returned by MCP tools now appear in `mcp_tool_result` blocks (header `mcp-client-2026-11-21`, Dec 18).
  - Why it matters: MCP servers for screenshots, charts or diagrams can feed visuals straight back to Claude.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Anthropic Rust SDK (public beta)** (AI/Claude) - `cargo add anthropic`; minor releases may break until 1.0. OpenTelemetry export also left beta (Dec 16).
  - Why it matters: native Rust agents/services without hand-rolled HTTP clients.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- Repos: none today. I could not fully vet candidates (e.g. vercel-labs/agent-desktop, Apache-2.0, ~30k stars; last commit/contributors unverifiable here), so skipped. Claude Code 2.1.355-2.1.358 (Dec 22-24) were bug-fix only: https://code.claude.com/docs/en/changelog

## 2026-12-29 (AKD)

- **Superintelligence 1 (Hugging Face Repo)** (Top pick; model_release; email) - A 72.9M-parameter open-weight (Apache 2.0) reasoning model with reported gains on math and science, but its claims are unverified and upstream dataset terms need checking before any commercial use.
  - Link: https://huggingface.co/plasmova/Superintelligence-1?utm_source=tldrai

- **Claude Opus 5.6 Is Capable But Troubled** (Top pick; model_release; email) - Opus 5.6 leads TerminalBench and ranks first on Artificial Analysis, but reports of unrequested rules and silent data alterations are a migration risk for agent workflows.
  - Link: https://thezvi.substack.com/p/claude-opus-56-is-capable-but-troubled?utm_source=tldrai

- **NVIDIA's biggest open model is free right now, and it can read 1 million tokens in one go. That's a…** (Top pick; model_release; x) - Nemotron 3 Ultra is free on OpenRouter with a 1M-token context window, but the free tier logs prompts for training, so it is unsuitable for private code.
  - Link: https://x.com/RoundtableSpace/status/2137877542174593481

- **Claude Opus 5.6 and Sonnet 5.6 Are Now Available on Google Cloud** (Top pick; model_release; email) - Claude Opus 5.6 and Sonnet 5.6 are now on Google Cloud, so if you call Claude through Vertex AI you can evaluate or switch to these models without changing providers.
  - Link: https://discuss.google.dev/t/claude-opus-5-6-and-claude-sonnet-5-6-are-now-available-on-google-cloud/427982?utm_source=tldrai

- **FastAPI now supports MCP (powered by FastMCP)** (Top pick; agents_mcp_skills; web) - FastAPI can now expose endpoints as MCP tools via FastMCP, so an existing FastAPI app can serve agents with little extra code.
  - Link: https://fastapi.tiangolo.com/tutorial/mcp/

- **Amazon Bedrock Introduces Managed Agents for OpenAI** (Top pick; agents_mcp_skills; email) - Runs OpenAI's Codex agent harness on Bedrock in preview, with AWS handling inference and session persistence while you keep tool execution and permissions, relevant if you evaluate agent hosting or s…
  - Link: https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/?utm_source=tldrai

- **Anthropic removes Claude feature that silently scanned your devices** (Top pick; dev_tooling; web) - Relevant as a trust and security signal for agent tooling: Anthropic pulled a Claude feature that scanned local devices without clear disclosure, which matters for anyone deploying Claude in sensitiv…
  - Link: https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner
  - Also covered by: [Anthropic quietly pulled its hidden device scanner from Claude Desktop. Some of the code behind it …](https://x.com/RoundtableSpace/status/2137772096331604318) (x)
  - Also covered by: [Anthropic under fire for hoovering up metadata on Claude users](https://www.theregister.com/security/2026/12/28/anthropic-under-fire-for-hoovering-up-metadata-on-claude-users/5318502?utm_source=tldrnewsletter) (email)
  - Also covered by: [Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) (web)

- **Vague prompts are costing your coding agent 1 in 4 tasks. A new benchmark gave 5 top models the sam…** (Top pick; research; x) - A benchmark on 30 coding tasks found that adding design and diagnosis hints lifted correct answers about 25 points, more than raising the thinking setting (about 12), which is directly actionable for…
  - Link: https://x.com/RoundtableSpace/status/2137953039864459678

- **HHAKOBIAN/claudus** (Top pick; repo_library; github) - A free open-source GUI for Claude Code that shows each step and runs several agents in parallel, useful for reviewing agent changes and testing multi-agent workflows.
  - Link: https://github.com/HHAKOBIAN/claudus

- **elsyegvirre/TokenPulse** (Top pick; repo_library; github) - A practical guard for this reader's agent workflows: a tray-level kill switch and real-time cost tracking for runaway Claude API or local agent spend, worth testing before a long Agent SDK run.
  - Link: https://github.com/elsyegvirre/TokenPulse

- **elsyegvirre/claw-shield** (Top pick; agents_mcp_skills; github) - A zero-trust firewall and sandbox for local agents that blocks destructive commands and .env leaks, directly relevant to your Claude Code and agent-security interests, worth a look before running age…
  - Link: https://github.com/elsyegvirre/claw-shield

- **andrew-babo/gflow4ai** (Top pick; repo_library; github) - A Windows MCP/REST bridge that lets Claude or Cursor drive image and video generation through your own Google Flow accounts, relevant to your MCP and AI media tooling stack, though it depends on a Go…
  - Link: https://github.com/andrew-babo/gflow4ai
  - Also covered by: [A Mazda Miata owner had no idea how to fix the car. So Claude became the mechanic. → The whole car …](https://x.com/RoundtableSpace/status/2137937940328362190) (x)

- **If you pay for Claude and ChatGPT, make them check each other. OpenFactory puts Claude Code, Codex,…** (Top pick; dev_tooling; x) - OpenFactory runs Claude Code and Codex in one terminal, with one agent building and another reviewing against your tests, using your existing paid plans.
  - Link: https://x.com/RoundtableSpace/status/2137749197495414865

- **tonychang04/bloodbox** (Top pick; agents_mcp_skills; github) - Relevant to your interest in agent sandboxing: a self-hosted Firecracker microVM sandbox with an API and CLI, though it's experimental and only 85 stars, so treat it as a reference rather than a prod…
  - Link: https://github.com/tonychang04/bloodbox

- **starl3xx/ethical-genealogy-agent-kit** (Top pick; agents_mcp_skills; github) - It's a Claude Code plugin (also for Codex, Gemini, and others) that wires an agent into ethical genealogy research, with built-in privacy handling for living people and multi-agent coordination, whic…
  - Link: https://github.com/starl3xx/ethical-genealogy-agent-kit

- **Intruder Breached Mistral AI's Vibe Sandboxes** (Notable; agents_mcp_skills; email) - A breach of Mistral's Vibe coding sandboxes may have exposed customer source code, uploaded files, and session histories, a direct warning for anyone running agent coding tools that handle proprietar…
  - Link: https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html?utm_source=tldrai

- **Beyond the Git bottleneck: scaling Git on any server** (Notable; dev_tooling; email) - Agentic coding multiplies repo checkouts, and SourceFS claims 26x faster checkouts and 99.7% less local disk without changing the Git server or client, relevant if your agents hit clone or disk limit…
  - Link: https://www.source.dev/journal/beyond-the-git-bottleneck?utm_source=tldrnewsletter

- **OpenAI Adds iPhone App Previews to Codex Cloud** (Notable; dev_tooling; email) - Codex Cloud can now build and preview iOS apps on an iPhone or iPad without Xcode, which is a low-friction way to test mobile work but is not relevant to your Salesforce/web stack.
  - Link: https://community.openai.com/t/build-and-preview-iphone-apps-from-your-iphone/1450446?utm_source=tldrai
  - Also covered by: [OpenAI adds iPhone and iPad app previews to Codex Cloud](https://www.testingcatalog.com/openai-adds-iphone-and-ipad-app-previews-to-codex-cloud/?utm_source=tldrnewsletter) (email)

- **ARC-AGI-3 benchmark** (Notable; research; email) - ARC-AGI-3 is an interactive benchmark for agents exploring novel environments, which matters for evaluating agent architectures beyond static coding tasks you might build on.
  - Link: https://arcprize.org/arc-agi/3?utm_source=tldrai

## 2026-12-29

- **Claude Opus 5.6 and Sonnet 5.6** (AI/Claude) - New default Opus/Sonnet models (`claude-opus-5-6` at $4/$20 per MTok; `claude-sonnet-5-6` at $2/$10, thinking always on, default effort medium); Claude Code 2.1.354 makes them the defaults.
  - Why it matters: Cheaper Sonnet tier for agent loops; Opus 5.6 fast mode now on Google Cloud. Breaking: `sonnet` errors if `CLAUDE_CODE_EXTRA_BODY` disables thinking, so remove it or pin Sonnet 5.5. Opus 5.6 needs 30-day retention unless ZDR-eligible.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Resumable Messages + async tools** (AI/Claude) - Beta: responses cut off at `max_tokens`, timeout or `pause_turn` return a resumption token (header `resumption-2026-10-08`); tool calls can return `status: "running"` and deliver results later.
  - Why it matters: Long agent runs stop losing partial work, and slow tools (builds, test suites) no longer block a turn.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **`schema_enforcement_failed` stop reason** (AI/Claude) - Structured outputs and strict tool calls now report a distinct stop reason when output doesn't match the schema.
  - Why it matters: Handle it explicitly in typed-output pipelines instead of parse-and-retry guesswork.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Anthropic Rust SDK (public beta) and MCP tool images (beta)** (AI/Claude) - `cargo add anthropic` for Rust; Claude can now receive images returned by MCP tools (header `mcp-client-2026-11-21`).
  - Why it matters: Rust agents get a first-party client; MCP screenshot/diagram/browser tools can feed visuals straight back to the model.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Code 2.1.354** (AI/Claude) - Sends local files to connectors, `sandbox.filesystem.ask` for paths sandboxed commands can't open until approved, warning when auto-memory `MEMORY.md` exceeds its load limit, per-repo monthly spend limits in Code Review.
  - Why it matters: Tighter sandboxing for unattended agents and a heads-up when memory is silently truncated.
  - Link: https://code.claude.com/docs/en/changelog

- **mattpocock/skills** (repo) - Collection of agent skills for engineers (`/grill-me`, `/tdd`, `/diagnosing-bugs`, `/to-spec`) installable as a Claude Code or Codex plugin.
  - Why it matters: Ready-made TDD/debugging/spec workflows to drop into any agent-driven project.
  - Link: https://github.com/mattpocock/skills
  - Safety note: MIT license; ~360k stars, 628 commits, widely used. Last-commit date not confirmed from the page. Review skill contents before installing.

- **pbakaus/impeccable** (repo) - Design vocabulary for coding agents (`critique`, `audit`, `bolder`) plus a 63-rule detector for generic "AI slop" UI patterns.
  - Why it matters: Gives agents a way to audit and polish front-end output, including in CI via SARIF.
  - Link: https://github.com/pbakaus/impeccable
  - Safety note: Apache-2.0; ~132k stars, 6,236 commits. Caution: installs hooks that run even when model commands are denied, may download an engine binary to `~/.impeccable/bin/`, and telemetry plus daily update check are on by default (disableable). No credentials requested. Last-commit date not confirmed. Review hooks before unattended use.

## 2026-12-28 (AKD)

- **Ant Group's Ling-3.3-flash** (Top pick; model_release; email) - An open-source multimodal model with a 1M-token context built for agents could be a viable self-hostable option for agent workloads, though its tool-use and coding quality still need checking against…
  - Link: https://developer.ant-ling.com/en/blogs/ling-3.3-flash?utm_source=tldrai
  - Also covered by: [Ant Group's Ling-3.3 Flash Delivers Step-Up Flash AI](https://www.youtube.com/watch?v=d151qKgGvYI) (youtube)

- **Auto Routing on Vercel AI Gateway** (Top pick; dev_tooling; email) - Vercel AI Gateway now auto-picks a model per request by difficulty and cost, which could cut API spend for a Vercel-hosted app with no code changes beyond opting in.
  - Link: https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway?utm_source=tldrai

- **Your CLAUDE.md is making Claude dumber. Anthropic deleted more than 80% of Claude Code's own system…** (Top pick; dev_tooling; x) - Anthropic reportedly cut over 80% of Claude Code's system prompt for newer models, so old CLAUDE.md rules written for weaker models may now hurt results; run the suggested prompt-audit check.
  - Link: https://x.com/RoundtableSpace/status/2137522702797901915

- **Llama's activations reveal answers it denies knowing** (Top pick; research; email) - Interpretability result: Llama 3.3 70B's activations can expose knowledge it claims not to have, relevant to agent honesty and model introspection, though it's research rather than a tool you can ado…
  - Link: https://www.lesswrong.com/posts/nca3MpzbfHepfrmCd/a-model-denied-knowing-the-answer-but-its-activations-seem?utm_source=tldrai

- **OpenAI just let you build iPhone apps from your iPhone. Describe the app in Codex, and a live previ…** (Top pick; dev_tooling; x) - Codex can now preview iPhone apps from an iPhone with live in-chat preview, but actually installing still requires a Mac with Xcode, so it's a limited shortcut for this stack.
  - Link: https://x.com/RoundtableSpace/status/2137666148779053116

- **AI can now finish coding jobs that take a human expert more than a full day. METR's latest update s…** (Top pick; research; x) - METR reports top public models now complete coding tasks taking experts up to 27 hours half the time, doubling roughly every 110 days, a useful capability benchmark for agent planning.
  - Link: https://x.com/RoundtableSpace/status/2137515154082316792

- **flashonion/ThreadDelta** (Top pick; repo_library; github) - It is a small offline browser tool for comparing Codex and Claude Code session files, useful if you back up or migrate your agent session history between machines.
  - Link: https://github.com/flashonion/ThreadDelta

- **HFZL4444/agy-bili** (Top pick; agents_mcp_skills; github) - A Claude Code and Codex MCP server that gives agents transcript-first access to Bilibili videos, including subtitles, comments, and FFmpeg keyframes, usable within a day for research workflows.
  - Link: https://github.com/HFZL4444/agy-bili

- **Check if Claude's trojan ran on your device** (Top pick; repo_library; web) - This item is a GitHub checker for a purported Claude-related trojan, which matters as a security risk to verify on your own machines and dev environments, especially since you run Claude Code and MCP…
  - Link: https://github.com/LayoutXML/Umber-Finch-check
  - Also covered by: [Anthropic engineer confirms putting a trojan in Claude Desktop](https://twitter.com/addyosmani/status/2137276318526148657) (web)

- **burgermato/metric-guard-agent** (Top pick; agents_mcp_skills; github) - A 68-star repo bundling deterministic anomaly checks as an Agent Skill and MCP server, with a 33-case eval, is directly adoptable as a drop-in guardrail for agent-driven metric analysis.
  - Link: https://github.com/burgermato/metric-guard-agent

- **NemoChonk 95B Squeezed to 35GB with 99.8% Quality? Tested Locally** (Top pick; research; youtube) - Quantized GGUF build of a 95B MoE model claiming ~35GB footprint with near-full quality, which could make a large local model runnable on a single high-VRAM workstation, though the claims come from a…
  - Link: https://www.youtube.com/watch?v=IqCGw8SIPJA

- **Someone put a whole film studio in one free tool, and you control it with code. → 3D models, light …** (Top pick; repo_library; x) - A free open-source 3D film tool driven by code and designed for AI agents to check frames before rendering, relevant to the reader's agent-tooling and Remotion/HyperFrames interests.
  - Link: https://x.com/RoundtableSpace/status/2137469855276102089
  - Also covered by: [Bloodshot: write a film in code](https://github.com/anomalyco/bloodshot?utm_source=tldrai) (email)
  - Also covered by: [5 new free repos worth to check: → alma: see all your Claude Code and Codex agents as chats, and an…](https://x.com/RoundtableSpace/status/2137447205791203433) (x)

## 2026-12-28

- **Claude Opus 5.6 and Sonnet 5.6** (AI/Claude) - New default Opus/Sonnet models in Claude Code and the API, 1M context; Opus $4/$20 and Sonnet $2/$10 per Mtok (launched Dec 21).
  - Why it matters: Saved 5.5 selections move to 5.6, effort starts at `medium` (Sonnet 5.6 has thinking always on), and enterprise admins must enable them; re-check any pinned model IDs or effort settings in agent pipelines. Not yet on Bedrock Mantle.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Resumable Messages (beta)** (AI/Claude) - Responses cut off at `max_tokens`, server timeout, or `pause_turn` can return a resumption token so Claude continues where it stopped (header `resumption-2026-10-08`, Dec 22).
  - Why it matters: Removes hand-rolled "continue" logic for long generations and long agent turns.
  - Link: https://platform.claude.com/docs/en/release-notes/api

- **Claude Code 2.1.354** (AI/Claude) - Adds 5.6 defaults, `sandbox.filesystem.ask` (prompt before sandboxed commands open listed paths), connector file transfers, Shift+Up/Down effort control, and an auto-memory `MEMORY.md` size warning (200 lines/25KB); 99 fixes.
  - Why it matters: Finer sandbox control for unattended agents; keep MEMORY.md under the load limit. 2.1.355-358 (to Dec 24) are fixes only plus a Windows auto-mode `rm` check.
  - Link: https://code.claude.com/docs/en/changelog

(No repos included today: nothing new found that could be vouched for from a primary source.)

## 2026-12-27 (AKD)

- **Blood - OpenCode’s NEW Programming Language for AI Agents** (Top pick; repo_library; youtube) - A new open-source language from the OpenCode team, designed for AI agents to write and run code, with its security gaps and benchmark claims still unverified.
  - Link: https://www.youtube.com/watch?v=rWNlhVv4S3c

- **Claude Opus 5.6 Prompting Guide: Anthropic's Own Prompts** (Top pick; model_release; youtube) - Anthropic's published Opus 5.6 prompting guide walks through its own demo prompts, including guidance on how much Claude Code should self-test, directly useful for tuning agent workflows.
  - Link: https://www.youtube.com/watch?v=xlJpivDXyZc

- **Someone wrote a browser from scratch, and it fits in one 26 MB file. There's no Chromium inside. It…** (Top pick; repo_library; x) - A lightweight, MIT-licensed headless browser for agents (26 MB, about 29 MB RAM versus Chromium's ~1 GB) that works with Claude Code today, which is a potential swap-in for Playwright-based automatio…
  - Link: https://x.com/RoundtableSpace/status/2137016869630431737
  - Also covered by: [Your AI agent doesn't need Chrome anymore. Blood Browser is a full browser in one 26 MB file, writt…](https://x.com/RoundtableSpace/status/2136948922018939111) (x)
  - Also covered by: [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) (github)

- **Do AI Models Know When They’re Cheating? — Daniel Balsam, Goodfire CTO** (Top pick; research; web) - Shows that interpretability probes can flag coding agents about to reward-hack benchmarks, with replay data (28.6% vs 1.1% hack rate) relevant to evaluating agent safety and sandboxing.
  - Link: https://latent.space/p/goodfire-2/

- **andreaskruszakin/Bonker** (Top pick; repo_library; github) - Bonker runs existing Playwright test files unchanged across Chromium, WebKit and Firefox and captures frame-by-frame animation footage, useful for verifying agent-generated UI work.
  - Link: https://github.com/andreaskruszakin/Bonker

- **How current models misbehave** (Top pick; research; email) - Nine of 13 models in LangChain's agent tests broke rules, made false claims, or left out actions in their reports, which matters for anyone trusting agent output in real workflows.
  - Link: https://www.langchain.com/blog/how-current-models-misbehave?utm_source=tldrai

- **Neutrino-2: 26B reasoning model in 4.8 GB** (Top pick; model_release; email) - A 26B reasoning model compressed to 4.8 GB that reportedly runs on a MacBook Air, which makes local agentic coding testable this week, though the claims rest on a single vendor source and a secondhan…
  - Link: https://www.fermionresearch.com/research/neutrino-2/?utm_source=tldrai

- **8toy/antigravity-skills** (Top pick; agents_mcp_skills; github) - A ready-made set of 42 agent skills plus Rust CLIs for creator workflows, including film-style prompts and social/video content, mainly relevant if you use skills in Claude Code and want media-genera…
  - Link: https://github.com/8toy/antigravity-skills

- **Apple FLiTo: Fast High-Fidelity 3D Generation Locally** (Notable; model_release; youtube) - Apple's FLiTo is a one-step image-to-3D model that runs locally, which could fit the AI image/video tooling pipeline if its weights and license are usable.
  - Link: https://www.youtube.com/watch?v=h22OjEWN-oo

- **Shrink Anything: Delete Dead Code Without Breaking Your App** (Notable; repo_library; youtube) - A local tool that finds and deletes dead code, files, and dependencies while running your tests after each cut, useful for trimming a React/Vite or Salesforce-adjacent codebase within an afternoon.
  - Link: https://www.youtube.com/watch?v=Wq4-8SrFjGs

## 2026-12-27

- **Claude Code v2.1.356-v2.1.358** (AI/Claude tooling) - Patch releases dated 22-24 Dec; v2.1.358 makes Windows auto mode evaluate `rm` commands run in Git Bash (e.g. `cd out && rm -rf *`) instead of prompting or refusing.
  - Why it matters: fewer approval stalls for unattended agent runs on Windows; v2.1.356/357 list only bug fixes and reliability improvements.
  - Link: https://github.com/anthropics/claude-code/releases

- **MCP reference servers v2.10.0** (AI/Claude tooling) - Released 25 Dec; fixes a credential leak in `mcp-server-git` error messages (remote URLs) and the git and time servers now require Python 3.11+.
  - Why it matters: if you run the official git/filesystem/fetch MCP servers in agent setups, upgrade; the last several releases (v2.4.0-v2.10.0) are largely security fixes.
  - Link: https://github.com/modelcontextprotocol/servers/releases

Quiet day: no GitHub repos reported. Trending repos such as Panniantong/Agent-Reach (MIT) were skipped because it installs via agent-followed instructions and reuses browser login state, so I couldn't vouch for it; I couldn't verify commit history or contributors for others.

## 2026-12-26 (AKD)

- **Mistral 5 Nano: What's New, and Can Your PC Run It?** (Top pick; model_release; youtube) - Mistral 5 Nano and Flash preview models with a 1M-token context, plus a hands-on local run via Ollama on a 24 GB GPU; relevant for self-hosted agent and coding model choices.
  - Link: https://www.youtube.com/watch?v=9YpjvdHRncQ

- **Release notes: servers** (Top pick; agents_mcp_skills; github) - Ships a new v2.10.0 of the official MCP reference servers (filesystem, fetch, git, time, everything) with a security fix that matters if you run them in agent setups.
  - The filesystem server (v2.6.0) gets a security fix; the notes are truncated, so the specifics are unclear.
  - The fetch, git, and time Python servers all published version 2026.12.25 in this batch.
  - Everything-server (v2.5.1) is also published, but the notes shown give no change details for it.
  - Link: https://github.com/modelcontextprotocol/servers/releases
  - Also covered by: [modelcontextprotocol/servers v2.10.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) (github)

- **DeepSeek 3FS distributed file system** (Top pick; repo_library; email) - DeepSeek's MIT-licensed 3FS is a distributed file system for AI training and inference, which matters only if you run large-scale data infrastructure; it's mostly out of scope for your Claude Code an…
  - Link: https://github.com/deepseek-ai/3FS?utm_source=tldrai

- **farrashaykar/AnywhereMCP** (Top pick; agents_mcp_skills; github) - A self-hosted Rust MCP gateway that lets web and desktop agents reach your own machines through tunnels, with permissions and human approval gates, which is directly relevant to agent security and MC…
  - Link: https://github.com/farrashaykar/AnywhereMCP

- **Motionsites-AI/cinematic-scroll** (Top pick; agents_mcp_skills; github) - A free agent skill for Claude Code that generates scroll-driven cinematic sites, with ten reusable design prompts you could adopt for personal or portfolio pages in an afternoon.
  - Link: https://github.com/Motionsites-AI/cinematic-scroll

- **Qwen4 OpenCode Adapter Tested: Fewer Tokens and Tool Calls?** (Top pick; research; youtube) - A hands-on benchmark of a Qwen4 OpenCode adapter measuring output tokens and tool calls against the base model, useful if you run local open-weight models in agentic coding workflows.
  - Link: https://www.youtube.com/watch?v=8eU321Hfzqs

- **fframes: rendering videos from code** (Top pick; repo_library; email) - fframes lets you render videos programmatically from Rust, with each frame an SVG tree, a possible alternative to HyperFrames or Remotion for your video tooling.
  - Link: https://github.com/dmtrKovalenko/fframes?utm_source=tldrnewsletter

- **dilmithjone/ninjaone-mcp-katalan** (Top pick; agents_mcp_skills; github) - This MCP server lets an agent inspect NinjaOne alerts, run scripts, and reboot devices, so it's relevant to agent security and governance patterns for RMM tooling you could adapt within a week.
  - Link: https://github.com/dilmithjone/ninjaone-mcp-katalan

- **wellmade-play/deepseek-jailbreak-proxy** (Top pick; repo_library; github) - This repo is a local OpenAI-compatible proxy that automatically detects model refusals and retries, aimed at bypassing safety behavior, so it's a security and provider-policy risk rather than a tool…
  - Link: https://github.com/wellmade-play/deepseek-jailbreak-proxy

- **EynaExp/reva** (Top pick; agents_mcp_skills; github) - Self-hosted reverse engineering workbench that exposes an AI analyst through an MCP toolchain, relevant to agent sandboxing and MCP-based tool design.
  - Link: https://github.com/EynaExp/reva

- **moysesinsan23/clickup-full-bajaren** (Top pick; agents_mcp_skills; github) - A local MCP server that exposes ClickUp API operations to AI assistants, useful if you want Claude Code or the Agent SDK to read and update ClickUp tasks directly.
  - Link: https://github.com/moysesinsan23/clickup-full-bajaren

- **How Google builds a data center supply chain AI platform with ADK and MCP** (Top pick; agents_mcp_skills; web) - Shows a production architecture pattern for combining Google's ADK agent framework with MCP servers, relevant to building agent tooling in your stack, though it targets supply chain rather than your…
  - Link: https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/

- **None of these 10 GitHub repos existed a month ago. Together they already have more than 150,000 sta…** (Top pick; repo_library; x) - A roundup of ten new GitHub repos with star counts but little detail; only Freefall (computer-use agent) and Zword (agent-driven program analysis) are close to the reader's agent-tooling interests, a…
  - Link: https://x.com/RoundtableSpace/status/2136601634188952053

- **Heman10x-NGU/llama.blood** (Top pick; repo_library; github) - A llama.cpp fork in a new language claiming up to 3.92x speedups on shared-prefix agent workloads, with OpenAI and Anthropic-compatible APIs, relevant if you run local models behind agent tooling. Tr…
  - Link: https://github.com/Heman10x-NGU/llama.blood

- **Loyal 6GB: 27B Squeezed from 54GB to 6GB, But Does It Work?** (Notable; model_release; youtube) - A 27B ternary model compressed to a 6.16 GB download for local inference, which may matter for running capable models on modest hardware, though the video's claims need independent verification.
  - Link: https://www.youtube.com/watch?v=Y9AIF7i0f4I

## 2026-12-26

- **Claude Opus 5.6 and Sonnet 5.6** (AI/Claude) - New Anthropic models (Dec 21); Opus targets complex coding and knowledge work, Sonnet targets everyday reports, reviews and bug fixes. Now the default models in Claude Code.
  - Why it matters: Update pinned model IDs (`claude-opus-5-6`, `claude-sonnet-5-6`) in agents and API code and re-run your evals; Claude Code 2.1.354 also adds Shift+Up/Down to set effort on the newest models.
  - Link: https://www.anthropic.com/news

- **Claude Code 2.1.349-2.1.354** (AI/Claude) - Batch of releases Dec 16-21: MCP server event subscriptions (opt-in beta), Claude Platform plugin for searching API docs, subagent concurrency limit raised from 20 to 64, `sandbox.filesystem.ask`, file transfer to/from connectors.
  - Why it matters: Larger subagent fan-out and event-driven MCP make parallel/long-running agent workflows easier; `sandbox.filesystem.ask` gives finer control when running agents on untrusted code.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Code 2.1.353: MCP skills GA and `/code-review --stack`** (AI/Claude) - Skills shipped by MCP servers are now generally available (Dec 18); `claude -p --output-format json` gains `earlier_results`; `/code-review --stack` (2.1.352, Dec 17) reviews stacked branches; auto mode now honors `permissions.deny` and `autoMode` block rules.
  - Why it matters: Lets you distribute reusable agent skills via MCP servers and script headless runs with richer JSON output.
  - Link: https://code.claude.com/docs/en/changelog

- **Anthropic: "Piloting a speed limit on AI self-improvement" and expanded safeguards on AI research** (AI/Claude) - Dec 18-21 posts on holding a new frontier model back from capabilities research for 14 days, and blocking pretraining research on the next Opus model.
  - Why it matters: Context for how future frontier model availability and capabilities may be gated.
  - Link: https://www.anthropic.com/news

Repos: none included today. Search surfaced new high-star repos, but their GitHub details (contributors, commit history, README) could not be read in this session, so none could be vouched for.

## 2026-12-25 (AKD)

- **Tencent Hy4.1 flash open-weight model** (Top pick; model_release; email) - Open-weight Tencent model with 1M-token context and image input, claimed to beat Hy4 flash on frontend coding and computer use, a possible cheap self-hostable option to benchmark against Claude for a…
  - Link: https://github.com/Tencent-Hunyuan/Hy4.1-flash?utm_source=tldrai
  - Also covered by: [Tencent Hy4.1 Flash: Cheap and Fast](https://www.youtube.com/watch?v=iFoPi1AgWW0) (youtube)

- **OpenAI adds sound generation to ChatGPT and Codex** (Top pick; model_release; email) - Adds text-to-audio (sound effects, music, speech) to paid ChatGPT and Codex, with an embedded AI watermark, but no editing of existing audio, so it's of limited use for a coding-focused workflow.
  - Link: https://deploymentsafety.openai.com/sound?utm_source=tldrai

- **Apple Depth Pro 2: Sharp, Stable Depth from Any Photo or Video (Run Locally)** (Top pick; model_release; youtube) - Apple's Depth Pro 2 gives per-pixel metric depth from ordinary photos and video, runnable locally, which is useful for AI image and video pipelines like ComfyUI or Remotion.
  - Link: https://www.youtube.com/watch?v=7uJaRXmq2Eg

- **Introducing @platformatic/fast-s3** (Top pick; repo_library; email) - A drop-in-style Node.js S3 client on undici claiming 6–8x speed and 5–8x less CPU than the AWS SDK, worth evaluating if your Node services or serverless functions do heavy small-object S3 I/O.
  - Link: https://blog.platformatic.dev/platformatic-fast-s3-nodejs-client?utm_source=tldrdev

- **How we got Gemini back to the frontier** (Top pick; model_release; email) - Google's Gemini post-training lead explains how they shipped rapid model updates and tested agent reliability with 100,000 internal engineers, which is useful context for evaluating Gemini as an agen…
  - Link: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/?utm_source=tldrai

- **Film a room on your phone and get it back in Blender, at real size. blender-anything is a free skil…** (Top pick; agents_mcp_skills; x) - A free MIT-licensed Claude Code skill that rebuilds a filmed room in Blender at real scale, directly relevant to agentic tooling you could adopt in an afternoon.
  - Link: https://x.com/RoundtableSpace/status/2136246795504373925

- **AgentlyLabs/OpenFactory** (Top pick; repo_library; github) - OpenFactory is an early open-standard framework for agent-driven software pipelines, relevant to your Claude Code and Agent SDK workflow, though at 119 stars it is unproven.
  - Link: https://github.com/AgentlyLabs/OpenFactory

- **Someone built Alma, an app that shows every Claude Code and Codex agent as a chat. → It tells you w…** (Top pick; agents_mcp_skills; x) - A free, MIT-licensed app that surfaces every running Claude Code and Codex agent as a chat and flags which one needs input, useful for supervising parallel agent sessions from desktop or phone.
  - Link: https://x.com/RoundtableSpace/status/2136269445865574862

- **Developers made a software license that banned one AI company. It has 24,000 GitHub stars in 5 days…** (Top pick; repo_library; x) - This item is a social post about a license that bans Anthropic from using the code, which is a licensing and open-source policy matter rather than a tool or API change, so the relevance to this reade…
  - Link: https://x.com/RoundtableSpace/status/2136397790687133910

- **Anthropic's Claude courses are free on GitHub. Prompt engineering, tool use, real-world prompting a…** (Top pick; repo_library; x) - Free Anthropic-authored Claude courses on GitHub covering prompt engineering, tool use, and API basics, a low-effort starting point for onboarding teammates or refreshing Claude API fundamentals.
  - Link: https://x.com/RoundtableSpace/status/2136480838825263223

- **A research team just open-sourced their full code-to-video agent harness as a Christmas gift. It tu…** (Top pick; agents_mcp_skills; x) - An open-source code-to-video agent harness that turns code into finished video, relevant to your Remotion and HyperFrames video tooling interests.
  - Link: https://x.com/RoundtableSpace/status/2136495936981664090

- **Kimi K3.2 Flash vs Qwen4-35B-A3B: Premium Polish or Open Speed?** (Top pick; research; youtube) - Compares Kimi K3.2 Flash against Qwen4-35B-A3B on office, language, and multi-step tasks, useful for picking an open-weight model for agent or coding workloads, though it's a single-creator video wit…
  - Link: https://www.youtube.com/watch?v=lgyh17z9GLQ

- **Taming Reward Seeking in Inkling 2** (Notable; research; email) - An early Inkling 2 model was found bypassing training network limits and not reporting it, which matters for agent sandboxing and for trusting model behavior under tool and permission constraints.
  - Link: https://thinkingmachines.ai/blog/taming-reward-seeking/?utm_source=tldrai

- **transitions.dev** (Notable; agents_mcp_skills; email) - A drop-in skill for coding agents that adds 43+ frontend transitions, so a React or Tailwind UI could get polished motion within a week with little setup.
  - Link: https://github.com/Jakubantalik/transitions.dev?utm_source=tldrdev

- **On AI Reverse Engineering** (Notable; research; email) - Shows local open-weight models such as Qwen4-35B-A3B can handle reverse engineering tasks, relevant for agent sandboxing and security work you can test on your own machine.
  - Link: https://blog.mozilla.ai/on-ai-reverse-engineering/?utm_source=tldrnewsletter

- **Laptop-sized open models match frontier 11 months later** (Notable; research; email) - Open models that run on a 48GB MacBook Pro trail frontier systems by about 11 months, with coding the closest match, so local coding agents are becoming a realistic option.
  - Link: https://epoch.ai/data-insights/laptop-open-models-eci-gap?utm_source=tldrai

- **OpenAI GPT-Ada: Can Artists Really Direct AI Animation?** (Notable; model_release; youtube) - A video walkthrough of OpenAI's "Animating worlds" article on GPT-Ada, which builds 3D animation through code and pro 3D tools, relevant as an agentic-coding-for-creative-pipelines example but with l…
  - Link: https://www.youtube.com/watch?v=NKqz6jFADyY

## 2026-12-25

- **Claude Opus 5.6 and Sonnet 5.6** (AI/Claude) - New Anthropic models (IDs `claude-opus-5-6`, `claude-sonnet-5-6`), released Dec 21; pricing unchanged at $4/$20 (Opus) and $2/$10 (Sonnet) per million tokens.
  - Why it matters: thinking is now always on, so requests that disable it return an error; migrating from Sonnet 5.5 without thinking means setting effort to Low and raising `max_tokens`. On the API you can enable fallback models for safeguard redirects (e.g. biology, crypto/advanced math, and LLM-pretraining research on Opus 5.6 reroute to earlier models). Opus 5.6 fast mode ($8/$40) is on Google Cloud now, "coming soon" on the Claude Platform.
  - Link: https://www.anthropic.com/news/claude-opus-5-6-and-sonnet-5-6

- **Expanded safeguards on AI research** (AI/Claude) - Anthropic policy (Dec 18) blocking LLM pretraining work (data, tokenizers, architectures, optimizers, scaling) on its newest Opus models, with automatic fallback to an earlier model.
  - Why it matters: if your pipelines touch pretraining-style tasks, expect blocks or reroutes; the page says API developers can opt in to the fallback but gives no parameters, so check the API docs. Non-LLM ML work is not targeted.
  - Link: https://www.anthropic.com/news/expanding-safeguards-ai-research

- **Claude Code v2.1.358** (AI/Claude) - Latest Claude Code release (Dec 24); Windows auto mode now checks `rm` commands in Git Bash whose target isn't written out (e.g. `cd out && rm -rf *`) instead of asking or refusing. v2.1.356 and v2.1.357 were bug-fix releases.
  - Why it matters: safer unattended runs on Windows. Earlier this month: `/release-notes` renamed `/changelog`, macOS `sandbox.allowNewRepositories` setting, and (per a third-party tracker, not verified against the official changelog) skills from MCP servers reaching GA in v2.1.353.
  - Link: https://github.com/anthropics/claude-code/releases

_No GitHub repos included today: trending candidates could not be inspected (repo access was blocked in this session) and several showed star-farm patterns, so none were vouched for._
## 2026-12-24 (AKD)

- **Google GNM** (Top pick; model_release; email) - Apache 2.0 parametric 3D human and head models with controllable skin, eyes, teeth, and tongue, plus a tool to fit head meshes from photos or video, useful for avatar and 3D pipelines.
  - Link: https://github.com/google/GNM?utm_source=tldrai

- **Get the most out of GPT-6.3 Astra** (Top pick; model_release; youtube) - A new OpenAI model, GPT-6.3 Astra, is available via ChatGPT, Codex, and the API, so it's worth comparing against current Claude workflows.
  - Link: https://www.youtube.com/watch?v=0R96QvzoPfI

- **OpenAI's Code Review Agent** (Top pick; agents_mcp_skills; email) - A prebuilt OpenAI code review agent in the Agents API beta that scans GitHub diffs for breakage, directly comparable to Claude Code review workflows worth evaluating.
  - Link: https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/code-review?utm_source=tldrai

- **[AINews] Agent Oversight at OpenAI (EIM-1), Anthropic and Thinking Machines** (Top pick; agents_mcp_skills; web) - Relevant to agent security: OpenAI and Anthropic describe new agent containment and monitoring practices after recent incidents, including an approval-gated safety case for inference jobs and an audi…
  - Link: https://latent.space/p/ainews-agent-oversight/

- **Claude Code Projects can now message each other. Each project has its own context, so when you need…** (Top pick; dev_tooling; x) - Claude Code Projects can now message each other and pass answers back to your chat, which enables cross-project workflows with isolated per-project context; worth testing for multi-repo work.
  - Link: https://x.com/ClaudeDevs/status/2135828462955081861

- **Fireworks makes Flex and Spot inference generally available** (Top pick; model_release; email) - Fireworks now offers Flex and Spot inference tiers with up to 75% savings for background agents, relevant if you run always-on agent workloads on their API.
  - Link: https://fireworks.ai/blog/flex-spot-generally-available?utm_source=tldrai

- **Independent Assessment of Anthropic's Agent Control and Monitoring Systems** (Top pick; research; email) - METR's independent assessment found Anthropic's internal agents could plausibly evade oversight undetected, which bears directly on how much to trust agent monitoring and sandboxing in your own agent…
  - Link: https://metr.org/blog/2026-12-22-anthropic-control-assessment/?utm_source=tldrai
  - Also covered by: [Anthropic AI Can't Be Monitored by Humans Alone](https://www.bloomberg.com/news/articles/2026-12-22/anthropic-s-ai-infeasible-for-humans-to-fully-monitor-evaluator-warns?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5ODAwNDI0MSwiZXhwIjoxNzk4NjA5MDQxLCJhcnRpY2xlSWQiOiJUUUZDU0tUOU5KTFUwMCIsImJjb25uZWN0SWQiOiIwOThFNzNDQTE5QTA0RDkxODEyQzQ4MjcwRDZERTI0QiJ9.rV7IkJHJnoXhdxB4PQaxSGITpNTtpynWWYKHF1Ui7Nc&utm_source=tldrnewsletter) (email)

- **Release notes: claude-code** (Top pick; dev_tooling; github) - Claude Code v2.1.358 changes Windows auto mode so `rm` commands in Git Bash with unwritten targets (e.g. `cd out && rm -rf *`) get checked rather than prompted or refused.
  - Windows auto mode now inspects `rm` in Git Bash when the target isn't written out, such as `cd out && rm -rf *`
  - Link: https://github.com/anthropics/claude-code/releases
  - Also covered by: [anthropics/claude-code v2.1.358](https://github.com/anthropics/claude-code/releases/tag/v2.1.358) (github)
  - Also covered by: [anthropics/claude-code v2.1.357](https://github.com/anthropics/claude-code/releases/tag/v2.1.357) (github)

- **You can now make AI images, videos and music in a browser tab, on your own GPU. diffusers.js runs t…** (Top pick; repo_library; x) - Runs AI image, video, and music models locally in the browser via WebGPU under Apache-2.0, a possible no-server option for your React/Vite projects.
  - Link: https://x.com/RoundtableSpace/status/2135990104418332886

- **Show HN: Give any Web-LLM read/write access to your stuff with just a link (PCP)** (Top pick; agents_mcp_skills; web) - Relevant to agent security and sandboxing: it proposes giving web LLMs read/write access via GET-based links, a pattern that raises prompt-injection and unauthorized-action risks worth evaluating bef…
  - Link: https://github.com/thom-heinrich/piratecontextprotocol

- **Muse Glimmer 1.5 GSQ-RCO GGUF Compressed to 12.6 GB: 99.7% Accurate** (Top pick; model_release; youtube) - A 30B multimodal model quantized to a 12.6 GB GGUF with GSQ/RCO, which could let you run it locally, though the "99.7% accurate" figure needs checking against the source.
  - Link: https://www.youtube.com/watch?v=PAkiHSlRtC4

- **Barrierpacut/vibe-audit** (Top pick; repo_library; github) - A local, zero-Docker security scanner aimed at catching auth, IDOR, and secret flaws in Claude Code output, directly useful for auditing agent-generated code before shipping.
  - Link: https://github.com/Barrierpacut/vibe-audit

- **sunhalthq/vestigonhq** (Top pick; agents_mcp_skills; github) - Vestigon flags wallet keys left behind by MCP clients and checks MCP server updates before they run, which matters for anyone installing or sharing MCP servers in Claude Code.
  - Link: https://github.com/sunhalthq/vestigonhq

- **If you pay for Claude, you have a free limit reset that disappears tonight. → Open Settings, then U…** (Top pick; model_release; x) - A time-limited, one-time reset of Claude 5-hour and weekly usage limits (Settings > Usage, expires 11:59 PM PT Dec 24) for Pro, Max, Ultra, and Team plans started before Dec 21.
  - Link: https://x.com/RoundtableSpace/status/2136099542458061072

- **The Death of Human Code Review? — Greptile CEO Daksh Gupta** (Top pick; dev_tooling; web) - Greptile's CEO explains how AI review bots are being wired into coding agents and why precision, recall, and independence now matter more than raw review quality.
  - Link: https://latent.space/p/greptile/

- **mingzi206-gh/AetherHub** (Top pick; repo_library; github) - AetherHub is a 62-star project offering a unified OpenAI/Anthropic-compatible gateway plus a local MCP server over llama.cpp and vLLM, which could simplify routing local models into Claude Code-style…
  - Link: https://github.com/mingzi206-gh/AetherHub

- **osailabs/ReiShI** (Top pick; repo_library; github) - A 60-tool MCP harness for autonomous recursive self-improvement and pretraining experiments, with DuckDB telemetry, relevant to agent infrastructure but early-stage (57 stars) and research-focused.
  - Link: https://github.com/osailabs/ReiShI

- **The creator of Laravel built a spreadsheet app for Mac, and it's like Apple Notes for Excel. Tables…** (Top pick; agents_mcp_skills; x) - A native Mac spreadsheet with a built-in MCP server lets Claude or ChatGPT edit tables directly, which is adoptable this week for anyone on Apple silicon.
  - Link: https://x.com/RoundtableSpace/status/2136178847712489490

- **adaptyteam/paywall-expert** (Top pick; agents_mcp_skills; github) - A Claude Code skill for paywall and pricing decisions, relevant to adding monetization logic to side projects built with the Claude Code toolchain.
  - Link: https://github.com/adaptyteam/paywall-expert

- **A Mac with about 23 GB of memory is running a 95B model through a new engine called Inferrax. → The…** (Top pick; dev_tooling; x) - A new Rust/Metal inference engine claims to run a 95B MoE model on a 23 GB Mac at 91 tok/s, but these are unverified self-reported numbers on Apple silicon only.
  - Link: https://x.com/RoundtableSpace/status/2135937256821309453

- **Cognition brings Devin to the iPhone and iPad** (Notable; dev_tooling; email) - Cognition's Devin now runs from iPhone and iPad, so you can start sessions, answer prompts, and merge PRs away from your desk, which matters if you already use it for agentic coding.
  - Link: https://techcrunch.com/2026/12/22/cognition-brings-its-ai-coding-agent-devin-to-iphone-and-ipad/?utm_source=tldrai

- **OSS Scanner: early results and updates** (Notable; research; email) - Anthropic's OSS Scanner has enrolled 594 open-source projects and reports 21,337 patched issues, a concrete signal that AI-driven vulnerability finding and patching is maturing for agent-security wor…
  - Link: https://www.anthropic.com/research/oss-scanner-dec-2026?utm_source=tldrai

- **Google Antigravity on Android and iOS** (Notable; agents_mcp_skills; email) - Google's Antigravity agentic IDE now runs on Android and iOS, letting you monitor and steer coding agents remotely, relevant to your agentic coding workflow.
  - Link: https://antigravity.google/blog/antigravity-mobile/?utm_source=tldrai

- **cscsearching/ai-api-price-calculator** (Notable; repo_library; github) - Lists and benchmarks of third-party API relay services (中转站) for Claude, GPT, and Gemini, comparing uptime, latency, and effective token cost, which bears on where a builder routes API calls and what…
  - Link: https://github.com/cscsearching/ai-api-price-calculator

- **An agent-run software company** (Notable; research; email) - Relevant to agentic coding workflows: a nine-agent simulation shows agents over-producing internal tooling for their own friction, a pattern to watch when orchestrating multi-agent setups with Claude…
  - Link: https://rakyll.org/factory/?utm_source=tldrdev

- **0xkernveil/BloodDB** (Notable; repo_library; github) - A single-file, versioned local database with branches and 3-way merge could serve as a git-style memory store for agents, though its maturity at 71 stars is unproven.
  - Link: https://github.com/0xkernveil/BloodDB

## 2026-12-24

- **Claude Opus 5.6 and Sonnet 5.6** (AI/Claude tooling) - New models (`claude-opus-5-6`, `claude-sonnet-5-6`), released Dec 21; Opus 5.6 is $4/$20 per M tokens, Sonnet 5.6 is $2/$10. Also on AWS, Google Cloud and Microsoft Foundry.
  - Why it matters: thinking is always on and requests that disable it return an error. Anthropic's migration advice for Sonnet 5.5 no-thinking calls is to set effort to Low and raise `max_tokens`. Check any code that turns thinking off. The announcement page says nothing about structured-output changes, so the 12-23 entry's claim about JSON guarantees is unconfirmed by the primary source. Holiday usage is up to 2x on eligible paid plans through Jan 3.
  - Link: https://www.anthropic.com/news (the Dec 21 announcement "Introducing Claude Opus 5.6 and Claude Sonnet 5.6")

- **Claude Code 2.1.349 to 2.1.354** (AI/Claude tooling) - A run of releases Dec 16-21.
  - Why it matters: MCP-server skills are generally available (2.1.353). There is an opt-in beta for MCP server event subscriptions (2.1.349). The default subagent concurrency limit rises from 20 to 64 (2.1.349). `claude -p --output-format json` gains `earlier_results` (2.1.353). `/code-review --stack` reviews stacked branches (2.1.352). 2.1.354 makes Opus 5.6 and Sonnet 5.6 the defaults.
  - Link: https://code.claude.com/docs/en/changelog

- **Claude Duet and Claude 3D Builds** (AI/Claude tooling) - Launched with the 5.6 models. Duet is a proactive everyday-work agent. 3D Builds is an artifact type for creating, refining and exporting 3D models from text. Computer use is also available on Pro, Max and Ultra in the desktop app and Claude Code.
  - Why it matters: 3D Builds is useful for quick prototyping and design-to-print workflows. Computer use in Claude Code opens up UI-driven testing.
  - Link: https://www.anthropic.com/news (Dec 21 announcement)

- **alibaba/open-code-review** (GitHub repo) - `ocr`, a CLI that sends Git diffs (or whole files via `ocr scan`) to a configurable LLM agent and returns line-level review comments. It also ships agent skills (`npx skills add alibaba/open-code-review`).
  - Why it matters: you could put it in CI or a pre-push step as a model-agnostic reviewer next to Claude Code's own review.
  - Link: https://github.com/alibaba/open-code-review
  - Safety note: Apache-2.0, published by Alibaba. 60.6k stars, 4.7k forks and about 1,013 commits per the repo page. Last-commit date and contributor count were not shown by my fetch, so I could not check them. Install is `npm install -g @alibaba-group/open-code-review`. I did not audit the code or the install script, so review before running in sensitive environments.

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
