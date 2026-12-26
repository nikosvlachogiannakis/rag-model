# Local Markdown RAG CLI

A minimal, local Retrieval-Augmented Generation (RAG) command-line tool built with Python, Poetry, NumPy, and [Ollama](https://ollama.com/). It indexes Markdown files from a directory, computes embeddings locally, retrieves the closest passages by cosine similarity, and answers questions grounded strictly in that context.

## Features

- **Document-agnostic**: Works with any Markdown corpus (runbooks, policies, notes, specs, courses, or manuals).
- **Local-first**: Uses Ollama's `/api/embed` and `/api/chat` endpoints on `localhost` by default.
- **Grounded prompting**: Instructs the chat model to answer only from retrieved chunks or reply `"I don't know"`.
- **Small footprint**: Relies only on `requests` and `numpy` on top of the Python standard library.

## How It Works

1. **Chunking**: Scans a directory for `*.md` files and splits on blank lines (`\n\n`) into non-empty chunks.
2. **Embedding**: Sends all chunks to `POST /api/embed` using `EMBED_MODEL` and stores the vectors in memory.
3. **Retrieval**: Embeds the incoming question and ranks chunks via cosine similarity (`top-k`).
4. **Generation**: Passes the retrieved chunks as context to `POST /api/chat` using `CHAT_MODEL`.

## Prerequisites

- **Python** (matching your project's `pyproject.toml` constraint)
- **[Poetry](https://python-poetry.org/)**
- **[Ollama](https://ollama.com/)** running locally (default: `http://localhost:11434`)
- Local models pulled in Ollama:

  ```bash
  ollama pull nomic-embed-text
  ollama pull qwen3:4b-instruct
  ```

## Poetry Setup & Essential Commands

### 1. Install Poetry (if not already installed)

Official installer (macOS / Linux):

```bash
curl -sSL [https://install.python-poetry.org](https://install.python-poetry.org) | python3 -
poetry --version
```

Or via `pipx`:

```bash
pipx install poetry
poetry --version
```

### 2. Install Project Dependencies

From the repository root:

```bash
# Install dependencies from poetry.lock (or resolve & create it if absent)
poetry install

# Skip installing the root package itself (handy for script-style repos)
poetry install --no-root

# Reproducible sync (also removes packages not in poetry.lock)
poetry sync
```

If you are initializing Poetry in an existing folder without a `pyproject.toml`:

```bash
poetry init
poetry add requests numpy
```

### 3. Everyday Poetry Commands

| Task | Command | Notes |
| --- | --- | --- |
| Run a script in the venv | `poetry run python rag.py` | No manual activation needed |
| Activate venv (Poetry 2.x) | `eval $(poetry env activate)` | `poetry shell` is a plugin in Poetry 2.x |
| Add a runtime package | `poetry add <pkg>` | Updates `pyproject.toml` and lockfile |
| Add a dev-only package | `poetry add --group dev pytest` | Skipped with `--only main` / `--without dev` |
| Remove a package | `poetry remove <pkg>` | Uninstalls and updates lockfile |
| Update dependencies | `poetry update` | Refreshes within `pyproject.toml` bounds |
| Inspect environment | `poetry env info` | Shows Python & virtualenv paths |
| Verify `pyproject.toml` | `poetry check` | Catches manifest/lock issues |

## Running the Assistant

1. Start Ollama (if it is not already running as a service):

   ```bash
   ollama serve
   ```

2. Place your `*.md` files in `docs/`.
3. Run your script:

   ```bash
   poetry run python rag.py
   ```

4. Ask questions at the prompt; exit with `Ctrl+C`.

## Customizing Sources, Formats, and Models

### Use a Different Folder or File Pattern

Update Step 1 in your script:

```python
DOCS_DIR = Path("knowledge_base")  # was Path("docs")
PATTERN = "*.md"                   # e.g., "*.txt" or rglob("*.md") for subfolders

chunks = []
for file in DOCS_DIR.rglob(PATTERN):
    chunks += [
        p.strip()
        for p in file.read_text(encoding="utf-8").split("\n\n")
        if p.strip()
    ]
```

### Target a Single Specific File

If you only want one file instead of a directory:

```python
source_file = Path("guides/manual.md")
chunks = [
    p.strip()
    for p in source_file.read_text(encoding="utf-8").split("\n\n")
    if p.strip()
]
```

### Support Non-Markdown Files (`.txt`, `.csv`, `.pdf`, `.html`)

- **Plain text / logs**: Change the glob pattern (e.g., `*.txt`) and keep `.read_text(encoding="utf-8")`.
- **Structured / rich formats (`.pdf`, `.docx`, `.html`)**: Add an extractor library with Poetry (for example, `poetry add pypdf` or `poetry add beautifulsoup4`), convert each file to text before chunking, and attach source metadata (`filename`, `chunk_id`) if you want citations in answers.

### Change Chunking Strategy

Splitting strictly on `\n\n` is simple, but:

- **Very long sections** can exceed embedding context windows or dilute retrieval scores.
- **Short headers or list items** can match queries without enough surrounding detail.

Consider heading-aware splitting or sliding-window character/token chunks with overlap once your corpus grows.

### Change Retrieval Depth, Models, or Ollama Host

Adjust the constants at the top of the script (and pull any new models first):

```python
OLLAMA = "http://localhost:11434"     # or a remote/LAN Ollama URL
EMBED_MODEL = "nomic-embed-text"      # must match an embedding model in Ollama
CHAT_MODEL = "qwen3:4b-instruct"      # must match a chat model in Ollama
```

And adjust `k` in `retrieve(question, k=3)` to return more or fewer passages. Note that **changing `EMBED_MODEL` requires re-embedding all chunks**—never mix vectors from two different embedding models.

## Limitations & Edge Cases

- **No persistence**: Vectors live in RAM and are recomputed on every launch.
- **Empty corpus**: If `chunks` is empty, `embed([])` / `chunk_vectors` will fail; add a guard before indexing.
- **No HTTP error handling**: Add `timeout=...` and `r.raise_for_status()` to `requests.post(...)` calls for safer debugging.
- **Exact-match blind spots**: Pure cosine similarity can miss exact IDs, codes, or SKUs compared to hybrid/keyword search.

## License

Specify your license (for example, MIT, Apache-2.0) in a `LICENSE` file.
