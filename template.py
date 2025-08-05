import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "resume_matcher"

list_of_files = [
    f"{project_name}/__init__.py",
    f"{project_name}/app.py",
    f"{project_name}/.env",
    f"{project_name}/config.yaml",
    f"{project_name}/requirements.txt",

    # Components
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/stage_00_resume_parser.py",
    f"{project_name}/components/stage_01_embeddings.py",
    f"{project_name}/components/stage_02_similarity.py",
    f"{project_name}/components/stage_03_ai_summary.py",

    # Pipeline
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/resume_match_pipeline.py",

    # Config
    f"{project_name}/config/__init__.py",
    f"{project_name}/config/configuration.py",

    # Constants
    f"{project_name}/constant/__init__.py",
    f"{project_name}/constant/constants.py",

    # Entity
    f"{project_name}/entity/__init__.py",
    f"{project_name}/entity/config_entity.py",

    # Exception
    f"{project_name}/exception/__init__.py",
    f"{project_name}/exception/exception_handler.py",

    # Logger
    f"{project_name}/logger/__init__.py",
    f"{project_name}/logger/log.py",

    # Utils
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/util.py",
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file {filename}")

    if not os.path.exists(filepath) or os.path.getsize(filepath) == 0:
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating empty file: {filename}")
    else:
        logging.info(f"{filename} already exists")
