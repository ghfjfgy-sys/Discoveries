# MIMIC X Skills Loader

MIMIC X now includes a thin wrapper around **Vercel Labs' open Agent Skills CLI** (the npm package named `skills`). The upstream project supports discovery, installation, listing, update checks, updates, lockfile restore, and one-off use of skills across many coding agents.

## Requirements

- Node.js 22.20 or newer
- npm / npx
- A terminal in the project directory

## Commands

Run these from the repository root:

```bash
bash scripts/mimic-x-skills.sh find web design
bash scripts/mimic-x-skills.sh add vercel-labs/agent-skills --skill web-design-guidelines -a codex
bash scripts/mimic-x-skills.sh add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code
bash scripts/mimic-x-skills.sh list
bash scripts/mimic-x-skills.sh check
bash scripts/mimic-x-skills.sh update
bash scripts/mimic-x-skills.sh install
```

The add command accepts a GitHub repository, URL, or local source and forwards supported options to the upstream CLI. Use the upstream help options to see all flags. The wrapper disables anonymous CLI telemetry for this invocation.

## Existing MIMIC X skills

The current skills are stored in .agents/skills/<skill-name>/SKILL.md. This is a portable layout used by multiple agent tools. The installer can add external skills to compatible coding-agent environments; choose the correct agent target, such as codex or claude-code, when installing.

## Safe installation workflow

1. Search for a skill by topic.
2. Inspect the source repository, owner, license, recent activity, and exact skill files.
3. Read the selected SKILL.md and any scripts it references.
4. Install only the required skill(s), not an entire bundle by default.
5. Review the generated diff and lockfile.
6. Run the relevant tests and check for unexpected file or permission changes.

Skills are executable influence over an agent's behavior even when their main content is Markdown. Treat third-party skills as untrusted input until reviewed. Never provide a skill with secrets, credentials, or broader permissions than its task requires.

## Important ChatGPT limitation

This loader is for supported coding-agent environments that can run Node.js and the Skills CLI. It does not install code into ChatGPT's private model runtime, change model weights, or grant persistent background execution. In ChatGPT conversations, the connected GitHub integration can retrieve MIMIC X instructions and I can apply relevant instructions while working; this is a separate mechanism from a local CLI installation.

## About hq-cut@hq-cut

The referenced GitHub repository omarhagras-ai/hq-cut currently exists but is empty (repository size 0; GitHub returns "This repository is empty" for its contents endpoint). It has no installable plugin manifest or source files, so MIMIC X does not install it. Re-check the exact repository or marketplace URL if its owner publishes a real plugin later.
