# UV Package Manager Setup Guide

This project now uses **uv**, a fast and modern Python package manager written in Rust.

## What is UV?

**uv** is a blazingly fast Python package installer and resolver written in Rust. It:
- ⚡ **Installs packages 5-10x faster** than pip
- 🔒 Ensures reproducible builds with lock files
- 🎯 Manages Python versions and virtual environments
- 📦 Replaces pip, pipenv, and poetry for most use cases

[Learn more](https://astral.sh/blog/uv)

## Installation

UV is already installed in your environment. To verify:

```powershell
uv --version
```

You should see output like: `uv 0.9.9`

## Project Structure

```
c:\Users\gopir\AIcode\
├── chatbot.py              # Main GenAI chatbot
├── chennai_weather.py      # Weather app
├── test_uv.py             # Import tests
├── requirements.txt        # pip-compatible requirements
├── pyproject.toml         # UV/PEP 517 project config
├── .env                   # Environment variables (secrets)
├── .gitignore            # Git ignore rules
├── .venv/                # Virtual environment (managed by uv)
└── README.md             # Project documentation
```

## Common UV Commands

### 1. **Sync Dependencies** (Install all packages from pyproject.toml)
```powershell
uv sync
```
This:
- Creates/updates `.venv` virtual environment
- Installs all dependencies
- Creates `uv.lock` (reproducible lock file)

### 2. **Add a New Package**
```powershell
uv add package_name
```
Example:
```powershell
uv add numpy  # Add latest version
uv add numpy==1.24.0  # Add specific version
uv add "numpy>=1.20,<2.0"  # Add with version constraint
```
This automatically:
- Updates `pyproject.toml`
- Updates `uv.lock`
- Installs the package in `.venv`

### 3. **Remove a Package**
```powershell
uv remove package_name
```
Example:
```powershell
uv remove requests
```

### 4. **Run Commands in Virtual Environment**
```powershell
uv run python script.py
uv run chatbot.py
uv run pytest tests/
```

### 5. **List Installed Packages**
```powershell
uv pip list
```

### 6. **Activate Virtual Environment**
```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Or use uv for commands
uv run python  # Interactive Python shell
```

### 7. **Create Lock File** (for reproducible installs)
```powershell
uv lock
```

### 8. **Update All Dependencies**
```powershell
uv sync --upgrade
```

## Using UV with This Project

### Setup (First Time)

1. **Sync dependencies:**
   ```powershell
   cd C:\Users\gopir\AIcode
   uv sync
   ```

2. **Add your OpenAI API key to `.env`:**
   ```env
   API_KEY=418a451ae5a6cf92e99a62f001216bb7
   OPENAI_API_KEY=sk-your_actual_key_here
   ```

3. **Run the chatbot:**
   ```powershell
   uv run chatbot.py
   ```

### Daily Development

```powershell
# Run scripts
uv run chatbot.py

# Install new package
uv add requests

# Run tests
uv run pytest

# Activate venv for terminal
.\.venv\Scripts\Activate.ps1
pip list
```

## pyproject.toml Configuration

The `pyproject.toml` file defines:

```toml
[project]
name = "genai-chatbot"
version = "1.0.0"
requires-python = ">=3.10"
dependencies = [
    "langchain>=1.0.0",
    "langchain-openai>=1.0.0",
    "openai>=1.0.0",
    "python-dotenv>=1.0.0",
    "requests>=2.31.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "black>=23.0.0",
]
```

### Installing Optional Dependencies

```powershell
# Install dev dependencies
uv sync --group dev
```

## uv.lock File

The `uv.lock` file is automatically generated and contains:
- Exact versions of all installed packages
- Hash verification for security
- Reproducible builds across machines

**Include in Git:** ✅ Yes (for reproducibility)
**Include in .gitignore:** ❌ No

## Comparing UV with Other Tools

| Feature | uv | pip | pipenv | poetry |
|---------|----|----|--------|--------|
| **Speed** | ⚡⚡⚡ Fastest | Slow | Medium | Medium |
| **Installation** | Easy | Easy | Easy | Complex |
| **Lock File** | Yes | No | Yes | Yes |
| **Python Version** | Manages | No | No | Yes |
| **Dependency Graph** | Yes | Basic | Yes | Yes |
| **Virtual Env** | Auto | Manual | Auto | Auto |

## Troubleshooting

### Error: "uv: command not found"

**Solution 1:** Install uv globally
```powershell
pip install uv
```

**Solution 2:** Use full path to uv
```powershell
python -m uv sync
```

### Error: "Failed to prepare..." or "Compilation failed"

**Solution:** Clear cache and retry
```powershell
uv sync --clear-cache
uv sync --upgrade
```

### How to Migrate from pip to uv

1. **Create `pyproject.toml`:**
   ```toml
   [project]
   name = "my-project"
   requires-python = ">=3.10"
   dependencies = [
       "requests",
       "python-dotenv",
   ]
   ```

2. **Sync with uv:**
   ```powershell
   uv sync
   ```

3. **Optional: Create lock file:**
   ```powershell
   uv lock
   ```

4. **Update scripts to use `uv run`:**
   ```powershell
   # Old: python script.py
   # New: uv run script.py
   ```

## Environment Variables with UV

`.env` file is loaded automatically by `python-dotenv`:

```env
API_KEY=418a451ae5a6cf92e99a62f001216bb7
OPENAI_API_KEY=sk-your_key_here
```

**Important:** Never commit `.env` to Git!

```powershell
# .gitignore should contain:
.env
.venv
__pycache__/
*.pyc
```

## Next Steps

### Try These Commands:

```powershell
# 1. See what's installed
uv pip list

# 2. Check for updates
uv sync --upgrade

# 3. Run the test
uv run test_uv.py

# 4. Run the chatbot (after adding OpenAI API key)
uv run chatbot.py

# 5. Add a new package (example)
uv add numpy pandas

# 6. Create an export for pip compatibility
uv pip compile pyproject.toml -o requirements-compiled.txt
```

## Resources

- [UV Official Documentation](https://docs.astral.sh/uv/)
- [UV GitHub Repository](https://github.com/astral-sh/uv)
- [PEP 517 - Build System Backend](https://www.python.org/dev/peps/pep-0517/)
- [pyproject.toml Specification](https://packaging.python.org/en/latest/specifications/pyproject-toml/)

## Tips & Best Practices

1. **Always commit `uv.lock`** — Ensures reproducible builds
2. **Use `uv run`** — Automatically uses the correct venv
3. **Use `uv sync`** — Before starting development
4. **Check `uv --help`** — Discover more commands
5. **Use `--upgrade`** — To update to latest compatible versions

---

**Happy coding with UV! 🚀**
