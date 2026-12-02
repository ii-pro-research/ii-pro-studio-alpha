# First steps with II PRO Studio

You only need Python for this walkthrough. This walkthrough requires no Git, Docker, Ollama, Node.js, API key or ChatGPT account.

## 1. Download and unpack

1. Install [Python 3.12 or newer](https://www.python.org/downloads/). If the Windows installer offers **Add Python to PATH**, select it.
2. [Download the project ZIP](https://github.com/ii-pro-research/ii-pro-studio-alpha/archive/refs/heads/main.zip).
3. Extract the ZIP and open the `ii-pro-studio-alpha-main` folder. You should see `README.md`, `Start-Studio.cmd` and `examples`.

## 2. Open Studio

**Windows:** Double-click `Start-Studio.cmd`. On the first run it creates a local Python environment. Keep the terminal window open.

**Linux:** Open a terminal in the extracted folder and run:

```sh
python3 -B -m ii_pro_ui --no-docker-probe
```

If the browser does not open automatically, copy the **full local URL** from the terminal to your browser. Keep that URL private because it contains your session key. Press **Ctrl+C** in the terminal to stop Studio.

For a first activity, open **Школа II PRO** (II PRO School), find the **MockExecutor** test mode, choose a ready-made lesson, click **Подготовить занятие** (Prepare lesson), then **Подтвердить MockExecutor** (Approve MockExecutor). Mock uses a fixed demonstration response and runs without a model or network access. The public Alpha ships without the SIWC cloud bridge. Live Ollama setup is separate.

## 3. Open Courier MVP

1. Open `examples/courier-mvp` inside the extracted folder.
2. **Windows:** double-click `Start-Courier.cmd`. **Linux:** in that folder run `python3 -B run_courier.py`.
3. In the Russian UI, choose a date. Enter **150000** for earnings (**Заработок**), **25000** for expenses (**Расходы**), and **12000** for distance (**Пробег**). Click **Сохранить** (Save). These values mean 1,500 roubles, 250 roubles and 12 km. The profit line (**Прибыль**) should show **125000** kopecks.
4. Review the weekly and monthly totals. **Скачать CSV** downloads the records.

The database is `II-PRO-Courier/courier.sqlite3` in your home folder. It persists across restarts. Stop the app before copying the file to your private backup. For existing data, see [the Courier README](../examples/courier-mvp/README.md#existing-data).

## 4. What ships in the ZIP and what gets created

| What you want to do | What you need |
|---|---|
| Open Studio and try Mock | Python and the full ZIP. The built UI is already in `ii_pro_ui/static`. |
| Use Courier MVP | Python and the `examples/courier-mvp` folder from the ZIP. Courier creates an empty database on first launch. |
| Register your own project in Studio | Git, a separate copy of your project with a commit, and your own file list. See the [project registry example](LOCAL_ENGINE_STUDIO.md#регистрация-своего-проекта). |
| Run a live local model | Ollama and a model matching the pinned profile. The ZIP does not include model weights. Start with Mock. |
| Repeat a private cloud session | The public build omits the external SIWC DevKit, its authorization and previous session data. |

Studio creates its state in `.local/school-v04-ui` inside the extracted folder. A fresh copy starts with empty history. These two launch paths require no `.env` file. Courier keeps its database separately in your home folder.

## Troubleshooting

- If a file is missing or the browser is blank, extract the full ZIP again. From the extracted root, check the package with `py -3.12 -B examples/check_alpha.py` on Windows or `python3 -B examples/check_alpha.py` on Linux.

- If Windows cannot find Python, reopen the terminal after installation and try `py -3.12 --version` or `python --version`.
- On Linux, if `python3 --version` is older than 3.12, select the newer executable explicitly, for example `python3.12`.
- If Studio reports `No module named ii_pro_ui`, run the command from the extracted folder containing `README.md` and `ii_pro_ui`.
- If the browser cannot connect, keep the terminal running and use the exact local address printed there.
- When reporting an issue, share your OS, Python version and the error text with personal paths and session keys removed. Keep databases, CSV exports and logs containing real records private.

[Инструкция на русском](FIRST_STEPS.ru.md) · [Technical setup](../ui/README.md)
