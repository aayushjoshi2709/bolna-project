# Bolna Backend Assignment

This project was built by **Aayush Joshi** as part of the backend hiring
assignment for Bolna.

## Author

**Aayush Joshi**

GitHub: https://github.com/aayushjoshi2709

LinkedIn: https://www.linkedin.com/in/aayushjoshi2709/

## Tech Stack

-   Python (3.11+ recommended)
-   uv (Python package manager)

## Setup & Installation Guide

Follow the steps below to set up and run the project locally.


### 1. Install Python

Make sure Python 3.11 or higher is installed:

``` bash
python --version
```

If not installed, download it from:\
https://www.python.org/downloads/

### 2. Install `uv`

#### Mac/Linux

``` bash
curl -Ls https://astral.sh/uv/install.sh | sh
```

#### Windows (PowerShell)

``` powershell
irm https://astral.sh/uv/install.ps1 | iex
```

Verify installation:

``` bash
uv --version
```

### 3. Create Virtual Environment

``` bash
uv venv
```

Activate the virtual environment:

#### Mac/Linux

``` bash
source .venv/bin/activate
```

#### Windows

``` bash
.venv\Scripts\activate
```

### 4 Install Dependencies

``` bash
uv sync
```

This will install all dependencies listed in `pyproject.toml`.

------------------------------------------------------------------------

## Run the Project

``` bash
uv run main.py
```
