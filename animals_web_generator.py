"""Generates an HTML page of animals, filtered by skin type."""
import json
import textwrap

DATA_FILE = "animals_data.json"
TEMPLATE_FILE = "animals_template.html"
OUTPUT_FILE = "animals.html"
PLACEHOLDER = "__REPLACE_ANIMALS_INFO__"
UNKNOWN_SKIN_TYPE = "Unknown"


def load_data(file_path):
    """Loads a JSON file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def read_file(file_path):
    """Returns the content of a text file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return handle.read()


def write_file(file_path, content):
    """Writes text to a file."""
    with open(file_path, "w", encoding="utf-8") as handle:
        handle.write(content)


def get_skin_type(animal_obj):
    """Returns the animal's skin type, or a fallback if it is missing."""
    characteristics = animal_obj.get("characteristics", {})
    return characteristics.get("skin_type", UNKNOWN_SKIN_TYPE)


def ask_skin_type(animals):
    """Lists the available skin types and returns the user's choice."""
    skin_types = sorted({get_skin_type(animal) for animal in animals})
    choices = {skin_type.lower(): skin_type for skin_type in skin_types}
    print("Available skin types: " + ", ".join(skin_types))

    while True:
        answer = input("Enter a skin type: ").strip().lower()
        if answer in choices:
            return choices[answer]
        print("That skin type is not in the list, please try again.")


def serialize_field(label, value):
    """Returns a single field as an HTML list item."""
    return (f'      <li class="card__fact">'
            f"<strong>{label}:</strong> {value}</li>\n")


def serialize_animal(animal_obj):
    """Returns a single animal as an HTML card."""
    characteristics = animal_obj.get("characteristics", {})
    locations = animal_obj.get("locations", [])

    output = '<li class="cards__item">\n'
    if "name" in animal_obj:
        output += f'  <div class="card__title">{animal_obj["name"]}</div>\n'
    output += '  <div class="card__text">\n'
    output += '    <ul class="card__facts">\n'
    if "diet" in characteristics:
        output += serialize_field("Diet", characteristics["diet"])
    if locations:
        output += serialize_field("Location", locations[0])
    if "type" in characteristics:
        output += serialize_field("Type", characteristics["type"])
    output += "    </ul>\n"
    output += "  </div>\n"
    output += "</li>\n"
    return output


def generate_html(template, animals):
    """Fills the template with cards, matching the placeholder's indent."""
    cards = "".join(serialize_animal(animal) for animal in animals)
    before = template.split(PLACEHOLDER)[0]
    indent = before[len(before.rstrip(" \t")):]
    cards = textwrap.indent(cards.rstrip(), indent).lstrip()
    return template.replace(PLACEHOLDER, cards)


def main():
    """Asks for a skin type and writes the matching animals to HTML."""
    animals = load_data(DATA_FILE)
    skin_type = ask_skin_type(animals)
    selected = [animal for animal in animals
                if get_skin_type(animal) == skin_type]

    html = generate_html(read_file(TEMPLATE_FILE), selected)
    write_file(OUTPUT_FILE, html)
    print(f"Wrote {len(selected)} animals to {OUTPUT_FILE}.")


if __name__ == "__main__":
    main()
