# Setting up a Python Environment

Environment contains:

Python Version + Installed Packages + Project Configuration

We need those to prevent conflicts between the project dependencies

## Virtual Environment

An isolated Python workspace.

Each project gets it own:

- Own packages
- Own dependencies
- Own configuration

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate Environment

```bash
.venv\Scripts\activate
```

## Deactivate

```bash
deactivate
```

---

## Installing Multiple Python Versions

## Objective

Install and switch between multiple Python versions on the same machine.

## 1. Install Multiple Version

## 2. Create Virtual Environment with Specific Version

### Python 3.11

```bash
py -3.11 -m venv py311_env
```

### Python 3.15

```bash
py -3.15 -m venv py315_env
```

## Verify Python Version Inside Virtual Environment

### Command

```bash
python --version
```

---

## Package Management Using pip

## Install a Package

Installing the package `requests`.

```bash
pip install requests
```

Output

```bash
Collecting requests
  Downloading requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting charset_normalizer<4,>=2 (from requests)
  Downloading charset_normalizer-3.5.3-cp315-cp315-win_amd64.whl.metadata (44 kB)
Collecting idna<4,>=2.5 (from requests)
  Downloading idna-3.21-py3-none-any.whl.metadata (7.2 kB)
Collecting urllib3<3,>=1.26 (from requests)
  Downloading urllib3-2.8.0-py3-none-any.whl.metadata (7.4 kB)
Collecting certifi>=2023.5.7 (from requests)
  Downloading certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
Downloading requests-2.34.2-py3-none-any.whl (73 kB)
Downloading charset_normalizer-3.5.3-cp315-cp315-win_amd64.whl (218 kB)
Downloading idna-3.21-py3-none-any.whl (69 kB)
Downloading urllib3-2.8.0-py3-none-any.whl (135 kB)
Downloading certifi-2026.11.20-py3-none-any.whl (127 kB)
Installing collected packages: urllib3, idna, charset_normalizer, certifi, requests
Successfully installed certifi-2026.11.20 charset_normalizer-3.5.3 idna-3.21 requests-2.34.2 urllib3-2.8.0

```

## Verify Installation

```bash
pip show requests
```

Output

```bash
Name: requests
Version: 2.34.2
Summary: Python HTTP for Humans.
Home-page: 
Author: 
Author-email: Kenneth Reitz <me@kennethreitz.org>
License: Apache-2.0
Location: C:\Python-TIPS\python-Tips\src\Assignment1\Task3\.venv\Lib\site-packages
Requires: certifi, charset_normalizer, idna, urllib3
```

## Update a Package

Upgrade the package to the latest available version.

```bash
pip install --upgrade requests
```

## List Installed Packages

```bash
pip list
```

Output

```bash
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.21
pip                26.2.2
requests           2.34.2
urllib3            2.8.0
```

## Remove a Package

Uninstall the package.

```bash
pip uninstall requests
```

Output

```bash
Found existing installation: requests 2.34.2
Uninstalling requests-2.34.2:
  Would remove:
    c:\python-tips\python-tips\src\assignment1\task3\.venv\lib\site-packages\requests-2.34.2.dist-info\*
    c:\python-tips\python-tips\src\assignment1\task3\.venv\lib\site-packages\requests\*
Proceed (Y/n)? y
  Successfully uninstalled requests-2.34.2
```
