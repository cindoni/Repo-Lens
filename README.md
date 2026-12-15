# RepoLens

RepoLens is a small command-line tool for getting a quick overview of a code repository. It reports the total number of files, their combined size, and a count by file extension.

## Run it

Requires Python 3.10 or newer. No third-party packages are needed.

```bash
python repolens.py
```

Point it at a different folder with an optional path:

```bash
python repolens.py ./path/to/project
```

RepoLens skips common generated and dependency directories, including `.git`, `node_modules`, `.venv`, and `__pycache__`. This first version focuses on a simple repository inventory; later updates can add language summaries and dependency insights.
