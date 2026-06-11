import os
from pathlib import Path

# Target directory
BASE_DIR = Path(r"D:\own_exp\fjb_gem")

# Define the folder architecture
directories = [
    "backend/app/api/endpoints",
    "backend/app/core",
    "backend/app/models",
    "backend/app/services",
    "backend/app/schemas",
    "frontend",
    "scrapers/spiders",
    "database/migrations",
    "notebooks"
]


def create_structure():
    print(f"Initializing project at: {BASE_DIR}")
    for dir_path in directories:
        full_path = BASE_DIR / dir_path
        full_path.mkdir(parents=True, exist_ok=True)
        
        # Add __init__.py to Python directories
        if "backend" in dir_path or "scrapers" in dir_path:
            init_file = full_path / "__init__.py"
            init_file.touch(exist_ok=True)
    
    print("Project structure created successfully!")


if __name__ == "__main__":
    create_structure()