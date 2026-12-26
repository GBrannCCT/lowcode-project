# lowcode-project

A minimal Flask web app with two pages:

- `/` says "Hello from Gerry"
- `/about` answers "What would you build if it took an evening instead of a quarter?"
- /contact tests contact input form

## Install

Requires Python 3.10 or newer. In Git Bash on Windows, from the project folder:

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
```

On macOS or Linux, use `python3` in the first command and activate with `source .venv/bin/activate`.

## Run

With the virtual environment activated:

```bash
python -m flask run --debug
```

Open http://127.0.0.1:5000. Press `Ctrl+C` to stop.

`--debug` is for local development only.
