import json
import os

# 1. Finds the folder where main.py lives
script_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Glues the folder path and the filename together
file_path = os.path.join(script_dir, "data.json")


def read():
    try:
        with open(file_path, "r") as file:
            return json.load(file) 
            
    except FileNotFoundError and json.decoder.JSONDecodeError:
        return []
        pass

def write(data):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)