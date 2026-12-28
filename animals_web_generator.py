import json
import textwrap

def load_data(file_path):
  with open(file_path, "r", encoding="utf-8") as handle:
    return json.load(handle)

def serialize_animal(animal):
  characteristics = animal.get("characteristics", {})
  locations = animal.get("locations", [])
  output = ""
  if "name" in animal:
    output += f"Name: {animal['name']}\n"
  if "diet" in characteristics:
    output += f"Diet: {characteristics['diet']}\n"
  if locations:
    output += f"Location: {locations[0]}\n"
  if "type" in characteristics:
    output += f"Type: {characteristics['type']}\n"
  return output

def main():
  animals_data = load_data("animals_data.json")
  with open("animals_template.html", "r", encoding="utf-8") as handle:
    template = handle.read()
    animals_info = ""
  for animal in animals_data:
    animals_info += serialize_animal(animal) + "\n"
    placeholder = "__REPLACE_ANIMALS_INFO__"

    before = template.split(placeholder)[0]

    indent = before[len(before.rstrip(" \t")):]

    animals_info = textwrap.indent(animals_info.rstrip(), indent).lstrip()

    html = template.replace(placeholder, animals_info)

  with open("animals.html", "w", encoding="utf-8") as handle:
     handle.write(html)

if __name__ == "__main__":
 main()

