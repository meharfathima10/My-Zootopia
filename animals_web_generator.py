import json
import textwrap


def load_data(file_path):
    """Loads a JSON file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def serialize_animal(animal):
    """Returns a single animal as an HTML list item."""
    characteristics = animal.get("characteristics", {})
    locations = animal.get("locations", [])

    output = '<li class="cards__item">\n'
    if "name" in animal:
        output += f"Name: {animal['name']}<br/>\n"
    if "diet" in characteristics:
        output += f"Diet: {characteristics['diet']}<br/>\n"
    if locations:
        output += f"Location: {locations[0]}<br/>\n"
    if "type" in characteristics:
        output += f"Type: {characteristics['type']}<br/>\n"
    output += "</li>\n"
    return output


def main():
    animals_data = load_data("animals_data.json")

    with open("animals_template.html", "r", encoding="utf-8") as handle:
        template = handle.read()

    animals_info = ""
    for animal in animals_data:
        animals_info += serialize_animal(animal)

    placeholder = "__REPLACE_ANIMALS_INFO__"
    before = template.split(placeholder)[0]
    indent = before[len(before.rstrip(" \t")):]
    animals_info = textwrap.indent(animals_info.rstrip(), indent).lstrip()

    html = template.replace(placeholder, animals_info)

    with open("animals.html", "w", encoding="utf-8") as handle:
        handle.write(html)


if __name__ == "__main__":
    main()
