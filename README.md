# RepoLens

RepoLens is a small command-line tool for getting a quick overview of a code repository. It reports the total number of files, their combined size, file counts by extension, and a language summary for recognized source files.

## Run it

Requires Python 3.10 or newer. No third-party packages are needed.

```bash
python repolens.py
```

Point it at a different folder with an optional path:

```bash
python repolens.py ./path/to/project
```

RepoLens skips common generated and dependency directories, including `.git`, `node_modules`, `.venv`, and `__pycache__`. The language summary recognizes common source extensions such as Python, Java, JavaScript, TypeScript, C, and C++. Files with unknown extensions still appear in the file type counts.

## JSON output

Use `--json` to print the summary as JSON for scripts or other tools.

```bash
python repolens.py ./path/to/project --json
```

The report includes the repository path, file count, total size in bytes, language counts, and file type counts.

## Excluding directories

Use `--exclude` to skip additional directory names. Repeat it to skip more than one name.

```bash
python repolens.py ./path/to/project --exclude generated --exclude vendor
```

Names are matched at every level of the repository. The default exclusions still apply.

## Largest files

Use `--largest` to list the requested number of files by size.

```bash
python repolens.py ./path/to/project --largest 5
python repolens.py ./path/to/project --largest 5 --json
```

With JSON output, each entry includes a relative path and its size in bytes.
