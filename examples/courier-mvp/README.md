# Courier MVP / Учёт заработка курьера

Accepted source revision: `ce08a276f845ad5f591816e599c7437cdae11eba`. The two Python files have the same bytes as that revision. This standalone copy starts with your own SQLite file.

Учёт заработка, расходов и пробега, редактирование записей, расчёт прибыли, итоги недели и месяца и CSV. Деньги хранятся в целых копейках, пробег в метрах, неделя начинается в понедельник. Интерфейс рассчитан на локальное использование.

## Run / Запуск

From this directory, with Python 3.12:

    python -B -c "from app import create_app; from wsgiref.simple_server import make_server; make_server('127.0.0.1', 8771, create_app('courier.sqlite3')).serve_forever()"

Open [http://127.0.0.1:8771/](http://127.0.0.1:8771/). Stop with Ctrl+C. Keep the SQLite file private, and stop the app before copying that file as a local backup. Use the same path to reopen it. The launcher above is for loopback only.

## Acceptance and attribution / Приёмка и вклад

**8/8**, approximately **3.47 s** in the independent Worker run. Checks covered the home page, daily totals, period boundaries, editing, invalid input, SQLite restart, CSV and local-access protection. The earlier candidate received **7/8** and was rolled back.

Architect supplied the plan. Local independently proposed an incorrect period and profit prediction. Engineer provided the application and one correction, and reported using the discrepancy to distinguish calendar boundaries from profit calculations. Executor applied the sealed sources and handled rollback. Codex changed exactly two UI labels by instruction and checked the result in a browser. The final accepted code includes those two changes. No final Architect review was run.

Recorded project usage: **3 cloud calls and 1 local call**. Local recorded 202 input and 196 output tokens. Cloud token totals and confirmed monetary charges are unavailable. Mechanisms do not attribute operator changes to model autonomy.

The application files use Python's standard library. See [licensing](../../docs/RELEASE_LICENSING.md) for publication scope. No database or private acceptance package accompanies this example.
