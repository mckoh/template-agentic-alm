# Demo Repository für Agentic ALM

## Repository & OpenCode-Setup

This repo follows a clear structure that is used to manage code and requirements, and manage the behaviour of coding agents.

```text
├── docs/
│   ├── 01_requirements.md    # Product requirements and constraints
│   ├── 02_architecture.md    # Tech-Stack and Data model
│   └── sprints/
│       ├── 01_sprint.md      # Sprint Backlog for Sprint 1
│       └── 02_sprint.md      # Sprint Backlog for Sprint 2
├── src/
│   └── main.py               # Main python file with source code
├── tests/                    # Unit-Tests für src/logic.py (Dateinamen: test_*.py)
├── .gitignore                # COnfiguration for git synchronization
├── AGENTS.md                 # Projektregeln & Leitplanken für OpenCode
├── LICENSE                   # MIT License file
├── Makefile                  # Cofiguration file for quick terminal commands
├── opencode.json             # Manifest file that guides model use
├── pyproject.toml            # Abhängigkeiten (streamlit, pytest, black, flake8, mypy)
├── pytest.ini
└── .venv/                    # Python-Umgebung (Python 3.12+)
```

## Prepare Models

This project uses two models. To ensure good model performance, I increase the models' context size and temperature individually. If possible (RAM capacity) a value of 32 x 1024 Tokens would be optimal. After experimenting on an Apple Silicone M4-Pro, the Size for Devstral was reduced to 25 x 1024 and that of Qwen to 15 x 1024 Tokens.

Use this to write the model manifests that are used by `/opencode.json`:

```shell
ollama create devstral-opencode -f models/Modelfile_devstral
ollama create qwen-opencode -f models/Modelfile_qwen
```

If you run `ollama list`, you should see `devstral-opencode` and `qwen-opencode` in the output list.

## Setup Environment

Execute this code on a new terminal to setup `.venv` installing the requirements, that are needed for this project.

**MacOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e .
pip install -e ".[dev]"
```

**Windows**
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
pip install -e ".[dev]"
```

## Use Agent

Here is a schematic guide on how to manage your GitHub repository in VS Code using **OpenCode**, starting directly in **Plan Mode** to develop your initial requirements.

### Environment & Git Baseline

Before launching OpenCode, ensure your VS Code workspace is cleanly synced and your Python environment is active.

1. **Open the Project:** Open the repository folder in VS Code.
2. **Activate Virtual Environment:** Open the integrated terminal (`Ctrl + ~` or `Cmd + J`) and activate `.venv`:
   * **macOS/Linux:** `source .venv/bin/activate`
   * **Windows:** `.venv\Scripts\activate`
3. **Sync with GitHub:** Ensure you are starting from a clean working tree on the latest commit:

```bash
git status
git pull origin main
```

### Launching OpenCode & Entering Plan Mode

OpenCode automatically reads `opencode.json` (model configuration) and `AGENTS.md` (project guardrails) upon startup.

1. **Start OpenCode:** Run the CLI inside your VS Code terminal:

```bash
opencode
```

2. **Switch to Plan Mode:** Press **`Tab`** to cycle modes until the prompt indicator shows **`Plan`** (read-only analysis and architectural planning—no files will be modified yet).

> *Note:* Keep **`Build`** mode (`Tab` again) reserved for when you are ready to write code or edit Markdown files.

### Phase 1: Developing Initial Requirements (`Plan Mode`)

Use Plan Mode to brainstorm, structure, and validate the contents of `docs/01_requirements.md` against your project rules in `AGENTS.md`.

1. **Reference Context Explicitly:** Use `@` to inject specific files into the prompt context so OpenCode respects your setup:

> `@AGENTS.md @docs/01_requirements.md @pyproject.toml Let's define the initial product requirements and constraints for this Streamlit application. Ask me clarifying questions about the core domain, user roles, and functional scope before drafting the specification.`

2. **Iterate on the Specification:** Answer OpenCode's questions to refine:
   * Functional Requirements (User Stories / Core Features)
   * Non-Functional Requirements (Performance, UI constraints)
   * Out-of-Scope items


3. **Transition to `Build` Mode to Write:**
   * Once the plan is solid, press **`Tab`** to switch to **`Build`** mode.
   * Prompt OpenCode to persist the agreed requirements:

> `Write the finalized requirements structure into @docs/01_requirements.md following the formatting rules in @AGENTS.md.`

### Phase 2: Architecture & Sprint Planning Loop

Follow the same **Plan $\rightarrow$ Build** cycle across your `docs/` hierarchy before touching `src/`:

| Step | Mode | Target File | Action / Prompt Focus |
| --- | --- | --- | --- |
| **1. Architecture** | `Plan` $\rightarrow$ `Build` | `@docs/02_architecture.md` | Derive data models, state management, and separation between UI (`src/main.py`) and business logic (`src/logic.py`). |
| **2. Sprint 1** | `Plan` $\rightarrow$ `Build` | `@docs/sprints/01_sprint.md` | Break down the MVP into testable tasks with clear acceptance criteria. |
| **3. Implementation** | `Build` | `@src/` & `@tests/` | Implement Sprint 1 tasks alongside `pytest` unit tests. |

### Verification & GitHub Synchronization Workflow

Before committing any OpenCode-generated changes to GitHub, run your local quality gates defined in `Makefile` and `pyproject.toml`.

1. **Run Quality Checks (in a second terminal tab or after exiting OpenCode):**

```bash
make check   # Or run black, flake8, mypy, and pytest directly
```

2. **Review Diffs in VS Code:** Open the **Source Control** panel (`Ctrl+Shift+G` / `Cmd+Shift+G`) to inspect every change made by OpenCode.
3. **Commit & Push to GitHub:**

```bash
git add docs/01_requirements.md
git commit -m "docs: define initial product requirements"
git push origin main
```

> (Tip: For feature implementation in later sprints, create a feature branch via `git checkout -b feat/sprint-1` before switching OpenCode to `Build` mode.)

### Quick Cheat Sheet: OpenCode Keybindings in VS Code

* **`Tab`**: Toggle between **Plan** (safe read/analyze) and **Build** (edit/execute) modes.
* **`@filename`**: Attach specific files (`@AGENTS.md`, `@Makefile`) to the prompt context.
* **`/init` or `/undo**`: Revert the last file modification made by OpenCode if an edit goes off track.
* **`Ctrl + C` (twice)**: Exit OpenCode back to the standard shell.
