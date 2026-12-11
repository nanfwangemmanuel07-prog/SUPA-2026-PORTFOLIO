# Day 12: Git practice with the shop API

Open this entire folder in VS Code. Use this fresh copy for Day 12; it contains the working client from the revised Day 11 lesson. Git must already be installed. No internet or pip packages are needed. On Windows use `py` if `python` is unavailable; on Mac/Linux use `python3` if needed.

## Baseline test
Terminal A: `python server.py` (leave running). Terminal B: `python client.py`. Expect Status 200, 7 records and NGN 16,800. Stop server with Ctrl+C before continuing with Git. Use the terminal in the project folder.

## First commit
```sh
git --version
git init -b main
git config --local user.name "SUPA Trainee"
git config --local user.email "trainee@example.invalid"
git status --short
git add .
git status --short
git commit -m "Save working Day 11 API baseline"
git log -1 --format=%s
```
The local identity is fictional; you may use a trainee code instead. For older Git, use `git init`, commit, then `git branch -M main`. Confirm `.gitignore` excludes sales_report.txt, .venv and .env; never commit secrets. Do not create a repo in your home directory or push this exercise online.

## Second commit
Follow slides 16-22: add a loop to report all items with quantity <= 2, and save that message in the report. Test using two terminals before staging. The list should be rice, garri, beans, oil, sugar, with the original total unchanged.
```sh
git diff -- client.py
git add client.py
git diff --cached -- client.py
git commit -m "Report low-stock shop items"
git log -2 --format=%s
git status --short
```
A clean short status prints no lines. The history shows two messages, newest first. Stop the server with Ctrl+C after tests.

## Homework
Change rice quantity from 2 to 4 in data/products.json. Test: total NGN 21,800; low stock excludes rice. Inspect diff, stage only data/products.json and commit `Update rice stock quantity`. Show three commits and clean status.
