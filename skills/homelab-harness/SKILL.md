---
name: homelab-harness
description: >
  Lets your AI agent document and safely change your homelab: Proxmox VE nodes, Raspberry Pi,
  NAS boxes, network gear and the services on top. It sets up homelab-harness, a template that
  gives the agent a Markdown wiki where every claim cites captured evidence, secret redaction,
  changes that are planned, approved and proven by measurement, and a read-only and guarded
  Proxmox VE toolkit. Use when the user wants to control, manage, document or automate their
  homelab or Proxmox with an agent, e.g. "control my homelab", "manage my Proxmox with the
  agent", "set up homelab-harness".
---

# homelab-harness: set up your homelab's agent workspace

This skill is the door to homelab-harness. The real work is done by two skills that live inside a
copy of the template, `llm-wiki` (document, answer, diagnose) and `infra-change` (plan, run and
record a change), together with the tools they call. This skill installs that copy. Ask the user
to confirm every command before you run it, one at a time, and show it first.

## 1. Already inside an installation?

Run `git rev-parse --show-toplevel` in the working directory (or in the directory the user names).
If that root contains both `.claude/skills/llm-wiki/SKILL.md` and
`.claude/skills/infra-change/SKILL.md`, the harness is already installed: say so and hand over.
If it fails, or the root lacks either file, continue to step 2.
Questions, documentation and diagnosis go to `llm-wiki`; changes to a host or service go to
`infra-change`; the root `AGENTS.md` routes everything else. Stop here.

## 2. Explain, then check the requirements

In a few lines, tell the user what they get: a private repository that holds their homelab's
wiki, where every claim cites evidence captured from their machines with secrets redacted, and a
change process in which the agent plans, gets approval, captures before and after, and proves the
result. The harness does not control a host by itself; the agent uses it, with the user's
approval for anything that writes.

Check the requirements: `git --version` (Git), `python3 --version` (3.10 or newer) and
`bash --version` (any Bash). If one of these is missing, say which and stop. The Proxmox toolkit
also needs Bash 4.4+ and OpenSSH; if either is missing, warn that the toolkit will not run until
it is installed, and go on (the wiki works without it).

## 3. Set it up

1. Ask where the copy goes (default `~/my-homelab`). If the directory exists and is not empty,
   stop and ask for another path; never clone over existing files.
2. `git clone https://github.com/rcarvalhoxavier/homelab-harness.git <dir>`, then work in `<dir>`.
3. `git remote rename origin upstream`, so template updates arrive later with a plain
   `git merge upstream/main`.
4. Recommend a **private** repository for the copy: the wiki will describe the network, its hosts
   and their weaknesses. If the user has created an empty one (no README, no license), run
   `git remote add origin <url>` and `git push -u origin main`. If not, skip it and tell them how
   to add it later with the same two commands.
5. Ask the user three questions first, because `bin/init` cannot ask them from an agent's shell:
   mode (`personal`, or `team` if several people maintain the homelab), exposure (`private`, or
   `public` if the wiki will be published) and the language of the wiki pages (a tag such as
   `en` or `pt-BR`; suggest the language you are speaking with them). Then run
   `bin/init --hooks --mode <mode> --exposure <exposure> --language <language>`: it creates
   `wiki/` and `.claude/rules/local.md` and installs the pre-commit hook. It never overwrites a
   file.
6. `git add wiki .claude/rules/local.md && git commit -m "wiki: initial schema"`, then
   `git push`, only if `origin` exists.

## 4. Next steps

- Reopen the agent inside `<dir>`: the two skills load from there.
- Try the example wiki first: `bin/wiki-lint --wiki examples/wiki --today 2026-07-01`, then ask
  "Using examples/wiki, is the Pi-hole pair actually redundant?"
- Fill in the `[CUSTOMIZE]` sections of `wiki/AGENTS.md` with `llm-wiki`.
- Give the agent read-only SSH to your hosts: `docs/ssh-access.md`.

## 5. Remove this skill

Offer to remove it; the copy's own skills take over from here:
`npx skills remove homelab-harness`, or `npx skills remove -g homelab-harness` if it was installed
globally. If it was copied by hand, delete its folder.

Everything else is in the README: https://github.com/rcarvalhoxavier/homelab-harness
