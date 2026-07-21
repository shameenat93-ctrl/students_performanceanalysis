from pathlib import Path

# Project root directory (current working directory)
ROOT_DIR = Path.cwd()

# List of files to create
files = [
    "src/components/dataingestion.py",
    "src/components/datapreprocessing.py",
    "src/components/modeltraining.py",

    "src/pipelines/dataingestionpipeline.py",
    "src/pipelines/datapreprocessingpipeline.py",
    "src/pipelines/modeltrainingpipeline.py",

    "src/utils/logger.py",
    "src/utils/exception.py",

    "config/config.yaml",
    "setup.py",
    "README.md",
    "requirements.txt",

    "webapp/templates/index.html",
    "webapp/app.py",

    # Optional package initialization files
    "src/__init__.py",
    "src/components/__init__.py",
    "src/pipelines/__init__.py",
    "src/utils/__init__.py",
    "webapp/__init__.py",
]

for file in files:
    file_path = ROOT_DIR / file

    # Create parent directories if they don't exist
    file_path.parent.mkdir(parents=True, exist_ok=True)

    # Create the file if it doesn't exist
    if not file_path.exists():
        file_path.touch()
        print(f"Created: {file_path}")
    else:
        print(f"Already exists: {file_path}")

print("\nProject structure created successfully!")