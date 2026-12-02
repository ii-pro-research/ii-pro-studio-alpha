# II PRO Studio

**New here? [Start with the step-by-step guide](docs/FIRST_STEPS.md).**

**Research paused.** II PRO Studio is an experimental local-first platform for scoped engineering sessions. This public Alpha contains the Studio UI, Core, local tools, evaluation machinery and Continuity export. The SIWC DevKit used in the private hybrid environment is outside the public distribution.

[Русский README](README.ru.md) · [Research outcomes](docs/RESEARCH_CLOSEOUT.md) · [Courier MVP](examples/courier-mvp/README.md) · [II PRO vs Codex protocol](experiments/ii-pro-vs-codex/README.md)

## Architecture

- **Studio and Core** carry tasks, runs, scoped approvals, budgets, artifact checks and an event journal. An execution with an `unknown` status requires reconciliation before further action.
- **Team and Local Engine** coordinate Architect, Local and Engineer. The Tool Broker restricts tool scope, and the Engineering Executor checks candidate origin, applies scoped file changes and supports rollback.
- **Docker Worker** runs separate functional acceptance. **School, Memory and Skill Engine** store and evaluate evidence and proposed knowledge. **Continuity** exports a bounded project handoff without transferring approvals or credentials.

## Evidence and limits

- **L.6.4c** — a private hybrid run passed 11/11 checks after one owner approval. This was one bounded task.
- **M.3** — Local produced useful fixes on some synthetic tasks. The v2.1 and v2.2 comparison pilots missed their preregistered primary criteria.
- **M.5** — no lesson from the live extraction series qualified for independent verification. The learning comparison never started.
- **Courier MVP** — an accepted two-file application passed 8/8 independent checks after a disclosed manual correction of two labels. The included code matches the accepted source.
- **M.8, II PRO vs Codex** — `BLOCKED / INCONCLUSIVE`. Zero of six competitive sessions started. No winner and no established economic advantage.

The evidence covers bounded workflows and small synthetic tasks. The public Alpha is research software. General autonomy, durable self-improvement and training of model weights were outside the demonstrated results.

## Run the public Alpha

Use Python 3.12 and a fresh checkout. On Windows:

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m ii_pro_ui --no-docker-probe

On Linux:

    python3.12 -m venv .venv
    .venv/bin/python -m ii_pro_ui --no-docker-probe

Open the loopback address printed by Studio. See [Studio setup](ui/README.md), [Local Engine](docs/LOCAL_ENGINE_STUDIO.md), [Core demo](examples/demo.py) and [Continuity](docs/STAGE_M1_CONTINUITY.md). Ollama and Docker apply to their separately configured live operations. The Foundation Alpha snapshot remains the published code baseline for this closeout.

II PRO-owned material is available under [0BSD](LICENSE), including for commercial use and redistribution without attribution. Bundled UI libraries are MIT-licensed. See [licensing](docs/RELEASE_LICENSING.md), [UI notices](ui/THIRD_PARTY_NOTICES.txt) and [security](SECURITY.md).
