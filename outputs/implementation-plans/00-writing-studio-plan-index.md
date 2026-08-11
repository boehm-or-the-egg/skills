# Writing Studio Implementation Plan Index

Date: 2026-08-01  
Specification: `outputs/writing-studio-design.md`

Execute these plans in order:

1. [`01-baseline-evaluations.md`](01-baseline-evaluations.md) — establish no-skill behavior before any skill files exist.
2. [`02-parent-package.md`](02-parent-package.md) — scaffold the plugin and implement `writing-studio` plus its six reference modules.
3. [`03-writing-voice.md`](03-writing-voice.md) — implement the authorized-corpus voice specialist and deterministic metrics.
4. [`04-manuscript-diagnostics.md`](04-manuscript-diagnostics.md) — implement evidence-first diagnosis and its report contract.
5. [`05-long-story-architect.md`](05-long-story-architect.md) — implement persistent story state and its validator.
6. [`06-integration-release.md`](06-integration-release.md) — run activation, collision, privacy, forward, regression, and packaging checks.

## Dependency map

```text
01 baseline evaluations
          │
          ▼
02 plugin + parent skill
      ┌───┼────────┐
      ▼   ▼        ▼
03 voice 04 diagnostics 05 long-story
      └───┼────────┘
          ▼
06 integration and release
```

## Shared execution rules

- The current workspace is not a Git repository. Replace commit steps with explicit checkpoint records under `work/checkpoints/`; do not initialize Git solely for this task.
- Preserve the approved specification. If implementation evidence requires a design change, record it in `work/design-deviations.md` and obtain user approval before changing scope.
- Complete each task's failing test or no-skill baseline before writing the behavior that makes it pass.
- Keep all user-facing deliverables inside `outputs/writing-studio-plugin/` and the final archive at `outputs/writing-studio-plugin.zip`.
- Keep temporary transcripts, raw test outputs, and unsanitized fixtures under `work/`.
- Use only synthetic, public-domain, or explicitly authorized text in checked-in evaluation fixtures.
- Use forward slashes in every path stored inside Markdown, JSON, YAML, CSV, and plugin metadata.
- Do not install the plugin or modify a personal marketplace unless the user separately requests installation.

## Approved-spec coverage

| Approved requirement | Owning plan and task |
|---|---|
| Hybrid plugin scaffold and metadata | `02-parent-package.md`, Task 1 |
| Parent routing and handoff contracts | `02-parent-package.md`, Task 2 |
| Good-story method, plot engineering, and taste profile | `02-parent-package.md`, Task 3 |
| Consequential creative risk | `02-parent-package.md`, Task 4 |
| Review and revision | `02-parent-package.md`, Task 5 |
| Interviewing and feedback | `02-parent-package.md`, Task 6 |
| Authorized-corpus voice analysis and replication | `03-writing-voice.md`, Tasks 1–6 |
| Evidence-first problem identification | `04-manuscript-diagnostics.md`, Tasks 1–5 |
| Long-horizon planning, continuity, and persistence | `05-long-story-architect.md`, Tasks 1–6 |
| Privacy, provenance, rights, and anti-imitation controls | `03-writing-voice.md`, Task 5; `06-integration-release.md`, Tasks 1 and 4 |
| Deterministic metrics and state validators | `03-writing-voice.md`, Tasks 2–4; `05-long-story-architect.md`, Tasks 2–3 |
| Baseline, activation, collision, regression, and forward evaluation | `01-baseline-evaluations.md`; `06-integration-release.md`, Tasks 1–5 |
| Official validation and distributable archive | `06-integration-release.md`, Tasks 5–6 |

Every approved capability has one primary owner. Cross-cutting privacy and integration checks deliberately have secondary owners.
