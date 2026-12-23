# Projects: master record

Projects outside a single client role, mostly AI engineering. Evidence paths are on this Mac under `~/Projects/`.

## Techlead Toolkit: Claude Code plugin for engineering leads ✅
Path: `~/Projects/techlead-toolkit` · sole author · Sep 2026 – present · used on Numo and Natureland
- Extracted per-project tech-lead tooling into one shared, config-driven Claude Code plugin with its own marketplace (`nizek-techlead`); each project only supplies a `.techlead/config.json` validated by a JSON Schema.
- 2 read-only subagents: `reviewer` (4 named audits: cross-repo API contract drift, pre-release audit, doc staleness, bug triage) and `client-update` (client progress report grounded in ClickUp, cross-checked against git history).
- 7 skills / slash commands: init, tech-audit, standup, release-notes, repo-map, client-changelog, task-board (matches tracker tasks to branches, commits and merge requests, flags where they disagree).
- Local MCP server (Node, zero dependencies) exposing 8 tools so a dashboard can run the git scanners; hardened by design: no shell (`execFile`), fixed executables, closed project set, allowlisted arguments, read-only, 90 s timeout, 256 KB output cap.
- Client-safety guardrails: forbidden-term list for client-facing text, per-client workspace isolation (each project config forbids reading the other client's tracker), never reports work as "live" without confirmation.
- Stack: Claude Code plugin format, Bash, Python 3, Node ES modules, JSON Schema, ClickUp, GitLab.

## Numo AI engineering workspace ✅
See `experience.md` → Numo. Multi-agent source-first pipeline, 17 agents, 13 skills, 64 memory entries, 122 page specs, task DAG for the V5 rebuild, decision gates.

## Fitfolio: multi-agent development test bed ✅
Path: `~/Projects/fitfolio` · sole author · Aug – Sep 2026
- Fitness portfolio product used to design and tune an orchestrated AI team: Orchestrator → per-platform Implementer → per-platform Senior Reviewer.
- 8 Claude Code agents (developer + reviewer for back end, mobile, web, admin) with Codex equivalents; PostToolUse hook that verifies edited code compiles.
- Ran 8 feature requests end to end (25 reports); iterated the process: removed a dedicated QA agent and folded its duties into reviewers, cut the token cost of process docs.
- Contract-first: OpenAPI 3.1 with generated TypeScript types shared by 4 platforms.
- Stack: Node/Express, Vitest + Supertest (85 back-end tests), Expo SDK 51, React 18 + Vite, TypeScript, ESLint/Prettier, GitHub Actions CI.

## AI SaaS idea generator ✅
Path: `~/Projects/saas` · sole author · Sep 2026 · likely from the "AI in Production" course (⚠️ confirm)
- Next.js 16 + React 19 + Tailwind 4 front end, Clerk authentication, FastAPI Python serverless function on Vercel, LLM responses streamed over Server-Sent Events via OpenRouter; API protected by Clerk JWT verification.

## Instant ✅
Path: `~/Projects/Instant` · FastAPI on Vercel calling an LLM through OpenRouter. Course exercise; too small for a resume on its own.

## Agent template kit ✅
Path: `~/Projects/template` · Oct 2026
- Reusable scaffolding for multi-agent teams: agent "soul" template (mission, input/output contracts, skills), SKILL.md skeleton, typed memory templates (decision, domain fact, gotcha, pattern, session log). Became the basis of the Numo agent team.

## PokerNightBuddy
Firebase Cloud Function Telegram bot (Telegraf), scaffold only. Not resume-worthy yet.

## Learning
- "AI in Production: Deploy Gen AI and Agentic AI at Scale" (Ed Donner, Udemy): working through it in 2026 (⚠️ confirm status / completion certificate).
