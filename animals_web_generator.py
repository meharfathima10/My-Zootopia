import json
def load_data(file_path):
  """ Loads a JSON file """
  with open(file_path, "r") as handle:
    return json.load(handle)

animals_data = load_data('animals_data.json')

for animal in animals_data:
    info = animal.get("characteristics", {})
    if "name" in animal:
        print(f"Name: {animal['name']}")
    if "diet" in info:
        print(f"Diet: {info['diet']}")
    if animal.get("locations"):
        print(f"Location: {animal['locations'][0]}")
    if "type" in info:
        print(f"Type: {info['type']}")
    print()