import json
import os

player_jokers = {
    "NORMAL": [{}],
    "FINE": [{}],
    "PRIME": [{}],
    "MYTHIC": [{}],
    "LEGENDARY": [{}],
}

s = json.dumps(player_jokers, indent=4)
print(s)

# get script directory for saving the dictionary to a normal_jokers file
# script_dir = os.path.dirname(__file__)
# data_file_dir = os.path.join(script_dir, "data/player_jokers.json")
#
# with open(data_file_dir, "w+") as file:
#     json.dump(player_jokers, file, indent=4)
