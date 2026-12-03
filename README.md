# Udemy Python daily projects

Each project lives in its own dated folder and has its own dependencies and virtual environment. Open this folder in VS Code with File → Open Folder.

## Run your first project

In a terminal:

```sh
cd /Users/kristofermagic/Development/udemy-python/projects/2026-12-03-day-001
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Run `deactivate` when finished. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead.

## Start another day

Copy `templates/daily-project` into `projects/` and name the copy `YYYY-MM-DD-day-NNN`, using your local date and course day number. For example: `2026-12-04-day-002`. Multiple projects on the same date can use different day numbers or a descriptive suffix.

Update that project's README and add a row to `progress.md`. Create a separate `.venv` inside the new project using the commands above. List third-party packages in that project's `requirements.txt`; Python standard-library modules need no entry. Keep course downloads and data inside the relevant project, and keep secrets out of source files.

## Work with Codex

Open udemy-python.code-workspace in VS Code, then open the Codex sidebar. Sign in if prompted. Start a new chat in this workspace and identify the daily project you want to work on. The root AGENTS.md contains the workspace conventions.

Example first prompt:

> Read AGENTS.md and projects/2026-12-03-day-001/README.md. Help me work on Day 001. I will provide the course exercise next.

For help while practicing:

> Review my Day 001 code and explain any bugs. Give me hints before showing a full solution.

You can also open this folder as a project in the Codex app. Start a new conversation there so its working directory is this Python workspace rather than Sweetest Photos.
