# Courier MVP / Учёт заработка курьера

Accepted source revision: `ce08a276f845ad5f591816e599c7437cdae11eba`. The two Python files have the same bytes as that revision. This standalone copy starts with your own SQLite file.

Учёт заработка, расходов и пробега, редактирование записей, расчёт прибыли, итоги недели и месяца и CSV. Деньги хранятся в целых копейках, пробег в метрах, неделя начинается в понедельник. Интерфейс рассчитан на локальное использование.

## Run / Запуск

**Windows:** double-click `Start-Courier.cmd`. **Linux:** from this folder, run `python3 -B run_courier.py`. Python 3.12 or newer is required. The launcher prints a loopback address and opens it in your browser. Stop it with **Ctrl+C**.

The launcher keeps your database in `II-PRO-Courier/courier.sqlite3` in your home directory. To back up the data, stop the app before copying the file to private storage. See the [Russian guide](../../docs/FIRST_STEPS.ru.md) or [English guide](../../docs/FIRST_STEPS.md) for example inputs and CSV export.

<a id="existing-data"></a>

### Existing data / Существующие записи

Stop the old server. To open an existing database, pass its path explicitly:

    python3 -B run_courier.py --data "/path/to/courier.sqlite3"

On Windows, run from PowerShell in this folder:

    .\Start-Courier.cmd --data "path-to-your-copy.sqlite3"

Replace the sample path with the path to your existing file. Never upload the database or CSV output containing real records.

## Acceptance and attribution / Приёмка и вклад

**8/8**, approximately **3.47 s** in the independent Worker run. Checks covered the home page, daily totals, period boundaries, editing, invalid input, SQLite restart, CSV and local-access protection. The earlier candidate received **7/8** and was rolled back.

Architect supplied the plan. Local independently proposed an incorrect period and profit prediction. Engineer provided the application and one correction, and reported using the discrepancy to distinguish calendar boundaries from profit calculations. Executor applied the sealed sources and handled rollback. Codex changed exactly two UI labels by instruction and checked the result in a browser. The final accepted code includes those two changes. No final Architect review was run.

Recorded project usage: **3 cloud calls and 1 local call**. Local recorded 202 input and 196 output tokens. Cloud token totals and confirmed monetary charges are unavailable. Mechanisms do not attribute operator changes to model autonomy.

The application files use Python's standard library. See [licensing](../../docs/RELEASE_LICENSING.md) for publication scope. No database or private acceptance package accompanies this example.
