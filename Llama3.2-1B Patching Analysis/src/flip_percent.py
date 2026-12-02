import json
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parent.parent / 'data'
PATCHING_FOLDER = Path(__file__).resolve().parent.parent / 'patching_data'

def readFile(file_path):
    if file_path is None:
        return []
    
    data = []

    with open(file_path, 'r', encoding = 'utf-8') as file:
        for line in file:
            data.append(json.loads(line))

    return data

