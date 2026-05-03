import os
from pathlib import Path

project_name = "DataScience_Project"

files = [
    ".github/workflows/.gitkeep",
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/utils/__init__.py",
    f"src/{project_name}/utils/common.py",
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",
    f"src/{project_name}/pipeline/__init__.py",      # ← fixed typo
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/entity/config_entity.py",
    f"src/{project_name}/constants/__init__.py",
    "config/config.yaml",                            # ← fixed typo
    "params.yaml",
    "schema.yaml",
    "main.py",
    "Dockerfile",
    "setup.py",                                      # ← fixed separator
    "research/research.ipynb",                       # ← fixed typo
    "templates/index.html"                           # ← fixed typo
]

for filepath in files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
        print(f"Created: {filepath}")
    else:
        print(f"Already exists: {filepath}")