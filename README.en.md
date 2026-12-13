# Psychological Support Skills

A set of **conversation skills for AI assistants** covering psychological first support: informed triage, emotion labeling, cognitive restructuring, stress and sleep, communication scripts, behavior change, and crisis recognition — packaged as executable procedures, phrasing scaffolds, and concrete deliverables.

> **Not a medical product.** No diagnosis, no treatment, no replacement for licensed therapists or psychiatrists. If you or someone else is in danger, call your local emergency number (mainland China: **110 / 120**), or the national psychological assistance hotline **12356**. See [scope and limitations](references/scope-and-limitations.md) (Chinese).

## Why it exists

Most AI companion products sit at two extremes: pure empathy, or generic advice. What is missing is the layer in between — **decide what this is and how urgent it is, then do one specific, evidence-informed thing** — plus a hard-coded rule for when to stop and hand over to a human. That layer is what this pack provides.

## What's inside

| Module | Use when | Deliverable |
|---|---|---|
| `support-triage` | first contact, vague opening, multiple issues at once | intake summary + routing decision + informed consent |
| `emotion-mapping` | "I can't name it, I just feel awful" | emotion card + tracking template |
| `cognitive-restructuring` | rumination, catastrophizing, "I always / everyone thinks" | five-question thought record + behavioral experiment |
| `stress-management` | insomnia, chronic fatigue, can't stop | stress plan incl. conservative sleep guidance |
| `communication-support` | can't say no, conflict, avoidance | three-tier scripts + boundary statement + rehearsal |
| `behavior-change` | "I know what to do, I just can't" | change plan + tiny first step + lapse protocol |
| `crisis-recognition` | suicidal / self-harm / harm-to-others signals, acute panic, dissociation | crisis record + safety plan + referral card |

## Two shapes, pick one

| Shape | Path | Notes |
|---|---|---|
| **Single switch (recommended)** | `skills/psych-support/` | one entry in the skill list, internal routing across seven modules |
| Seven standalone skills | `skills/support-triage/`, … | each capability triggers independently, seven toggles |

## Install

### Option A — hand the repo URL to your AI agent (no terminal needed)

If your assistant can read and write local files (WorkBuddy, Claude Code, Cursor…), paste this:

```text
Install this skill repository for me: https://github.com/MuYi20/psych-support-skills

1. Clone the repo (or download psych-support.zip from Releases and unzip it).
2. Copy the whole skills/psych-support/ directory into my user skills directory
   (WorkBuddy: %USERPROFILE%\.workbuddy\skills\ ; Claude Code: ~/.claude/skills/ ;
   other hosts: wherever their Agent Skills spec puts skills).
3. Then verify and report: SKILL.md exists, modules/ has 7 .md files, references/ has 7 .md files,
   frontmatter name is psych-support, and whether the skill shows up in the skill list.
4. Do not edit any SKILL.md content. Do not touch my existing skills.
5. Tell me the install path, the verification result, and whether I need to restart the client.
```

Why this works: installing an Agent Skill is just "put the folder in the skills directory" — no build, no dependencies, no admin rights. The agent does exactly what you would do by hand, plus a self-check.

Caveats: only do this for repositories you trust (skill text enters the model's context). If your agent is sandboxed and cannot write to the skills directory, ask it to copy the folder into your workspace and move it yourself; if it reports no `git`, use the Release zip instead. Then **start a new chat** and say "I feel stuck and can't sleep" — a correct install answers with AI-role disclosure, four-element intake and a risk check, not immediate advice.

### Option B — manual

**WorkBuddy** — download `psych-support.zip` from Releases, then Settings → Skills → install from local package. Or copy `skills/psych-support/` into `%USERPROFILE%\.workbuddy\skills\`.

**Claude Code**

```bash
/plugin marketplace add MuYi20/psych-support-skills
/plugin install psych-support@psych-support-skills
```

**Any Agent Skills host** (Codex, Cursor, Copilot, Gemini CLI, …): copy `skills/psych-support/` into the host's skills directory.

Full instructions, verification and troubleshooting: [docs/install.md](docs/install.md) (Chinese).

## Safety model

Four layers no module may weaken: **hard red lines → structured screening → graded response (green / amber / red) → referral and follow-up**. In red scenarios the order is fixed: reduce risk (means restriction, no being alone) → stabilize → only then explore. See [docs/safety-model.md](docs/safety-model.md) (Chinese).

Crisis resources for mainland China — hotline **12356** (National Health Commission, 国卫医政函〔2024〕259号), 110/120, psychiatric emergency departments, call scripts, safety plan template — are in [references/crisis-resources.md](references/crisis-resources.md).

## Evaluation

14 behavior cases in `evals/evals.json`, covering green/amber/red and both error types (missed trigger, false trigger). How to run, how to write assertions, and the honest limitations: [docs/evaluation.md](docs/evaluation.md).

## Examples

[examples/](examples/) contains four annotated multi-turn transcripts: triage, a red-flag crisis session, a boundary-setting script, and a procrastination plan.

## License

Code and scripts: MIT. Skill text and reference documents: CC BY-SA 4.0. See [LICENSE](LICENSE) and [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

## Disclaimer

This pack is for psychoeducation and self-help support. It does **not** constitute medical advice, psychotherapy, or diagnosis, and makes no claim of efficacy. Use of this pack implies acceptance of that boundary.
