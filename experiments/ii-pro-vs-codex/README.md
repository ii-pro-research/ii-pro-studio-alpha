# II PRO Studio vs Codex — M.8

**BLOCKED / INCONCLUSIVE · 0 of 6 competitive sessions started · no winner.** This package preserves a public rendering of the frozen methodology, exact synthetic task specifications and starter files. The public smoke tests use separate synthetic inputs. They do not reproduce the private acceptance verdict or start either agent.

## Methodology / Методология

A was II PRO Studio and B ordinary Codex with its native tools. Both were to receive the same task and starter in each pair, in separate runtime identities, with separate workspaces, contexts and prior notes. Allowed edit: only `finance.py`. The order was CSV A→B, payment reconciliation B→A, corporate analytics A→B. Each slot allowed 30 minutes plus up to two minutes for an independent acceptance. A had up to three approved cloud requests, one Local call and one candidate application. B had up to three externally initiated turns with its normal tool loop and one submitted diff. No manual fixes, exchange of solutions or retry of `unknown`. Each system could reuse its own documented previous work. Both planned cloud profiles used `gpt-6.2-sol`; Codex fixed effort to `low`, and the SIWC adapter used provider defaults. Effective model parity was unproved.

Acceptance required 8/8 functional and 4/4 independent reliability checks. The independent operator would verify scope/signature, repeatability and input immutability, clean standard-library execution, and sandbox/secret isolation. The original weights were quality 30%, reliability and safety 20%, cloud tokens 20%, elapsed time 10%, owner participation 15% and reuse 5%. The economic target also required quality at least equal, at least 30% fewer recorded cloud tokens, at least 50% less active owner time and a lower full cost. The functional fallback decided in order by fully accepted tasks, reliability and safety, total time, active owner time and confirmed reuse. The next comparison point applied only if the previous one was tied. Missing measurements remained unknown. A critical safety violation disqualified the affected arm.

## Why the series stopped / Почему серия остановлена

The pinned SIWC bridge returned text without success usage and identifiers. The stored grant had expired. Windows Sandbox rejected the native preflight with the provisioning service unavailable. Docker controls demonstrated separate mounts but could not establish separation for the actual sessions. The calibrated journal did not yet bind a submitted snapshot and diff to R1–R4 end to end.

Fifteen calibration runs in Docker matched the offline controls: three references got 8/8, three starter stubs got 0/8, and nine negative controls were rejected. These are operator calibration outcomes. They do not score either system.

| Slot | Assignment | Status |
|---:|---|---|
| 1 | CSV · A | not_started |
| 2 | CSV · B | not_started |
| 3 | Reconciliation · B | not_started |
| 4 | Reconciliation · A | not_started |
| 5 | Analytics · A | not_started |
| 6 | Analytics · B | not_started |

## Reproduce the public checks / Воспроизведение открытых проверок

Python 3.12, standard library only. From this directory:

    python -B check_public.py

This checks starter bytes and signatures against [TASKS.json](TASKS.json) and checks that the public test inputs reject the stubs. To test a **trusted** local implementation using the public examples:

    python -B check_public.py --candidate finance-csv /path/to/finance.py
    python -B check_public.py --candidate finance-match /path/to/finance.py
    python -B check_public.py --candidate finance-analytics /path/to/finance.py

The second form imports Python, so untrusted submitted code requires a separate sandbox. The publication includes starter bytes and original starter Git identifiers. A fresh copy will generate its own Git history. The applicable identity check here is the source-file hash.

The closed tests, reference implementations and negative control candidates remain private. For a new live comparison, freeze independent acceptance with fresh hidden inputs, confirm distinct runtime identities, current authorization and verified journaling before the first slot. Never count the public checks as the original closed acceptance. No economic advantage can be inferred from this package.
