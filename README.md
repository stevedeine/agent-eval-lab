# agent-eval-lab

A workbench for building, evaluating and red-teaming a small AI agent.

## Set up

Needs Python 3.12 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set your Claude API key for the current Terminal session. The key isn't shown as you paste it, and it isn't saved to your shell history.

```bash
read -rs "ANTHROPIC_API_KEY?Paste your API key, then press Return: " && export ANTHROPIC_API_KEY
```

That line is for zsh, the default shell on a Mac.

## Run

```bash
python hello.py
```

It makes one API call and prints the reply. The key is only ever read from the environment, so it never appears in this repo.
