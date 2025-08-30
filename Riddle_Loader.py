"""
ICD2O7-1
Armaan & Subu
Pirate's Escape: Riddle Loader
"""

import json
import os


def riddle_loader():
    riddle_keys = ["bottle", "dubloon", "chest", "compass", "map", "spyglass", "cannon", "shoe"]

    # Get the directory of the current script
    script_dir = os.path.dirname(__file__)

    # Construct relative paths
    json_path = os.path.join(script_dir, "Riddles.json")
    txt_path = os.path.join(script_dir, "Riddles.txt")

    with open(json_path, "r") as infile:
        riddles = json.load(infile)

    with open(txt_path, "r") as riddle_file:
        riddle_num = int(riddle_file.read())

    riddle_num += 1

    if riddle_num > 7:
        riddle_num = 0

    with open(txt_path, "w") as riddle_file:
        riddle_file.write(str(riddle_num))

    return riddles[riddle_keys[riddle_num]], riddle_keys[riddle_num]
