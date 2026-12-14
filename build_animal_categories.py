
import json
import re
from pathlib import Path
from transformers import AutoConfig

MODEL_NAME = "google/vit-base-patch16-224"

animal_keywords = [
    "whale", "orca", "dolphin", "narwhal",
    "crab", "lobster", "crayfish", "octopus",
    "penguin", "bird", "eagle", "owl",
    "dog", "cat", "bear", "wolf", "fox",
    "elephant", "monkey", "fish", "shark",
    "eel", "frog", "snake", "turtle",
    "butterfly", "beetle", "spider",
    "horse", "zebra", "deer", "rabbit",
    "kangaroo", "squirrel", "otter", "seal",
    "insect", "ant", "bee", "cricket",
    "dragonfly", "starfish", "jellyfish",
    "tiger", "lion", "leopard", "giraffe",
    "camel", "pig", "sheep", "goat",
    "cow", "buffalo", "bison", "rat",
    "mouse", "hamster", "mole", "mink",
    "ferret", "badger", "sloth", "gorilla",
    "chimpanzee", "orangutan", "lemur",
    "flamingo", "parrot", "swan", "duck",
    "goose", "hawk", "falcon", "penguin",
    "salmon", "trout", "stingray", "ray"
]

excluded_labels = {
    "spider web, spider's web",
    "teddy, teddy bear",
    "birdhouse",
    "catamaran",
    "dogsled, dog sled, dog sleigh",
    "horse cart, horse-cart",
    "barrow, garden cart, lawn cart, wheelbarrow"
}

print("Loading model labels...")

config = AutoConfig.from_pretrained(MODEL_NAME)

animal_labels = []

for label in config.id2label.values():
    label_lower = label.lower()

    matches = any(
        re.search(r"\b" + re.escape(keyword) + r"\b", label_lower)
        for keyword in animal_keywords
    )

    if matches and label not in excluded_labels:
        animal_labels.append(label)

animal_labels = sorted(set(animal_labels))

output = {
    "source": "ImageNet-1k",
    "categories": animal_labels
}

output_path = Path("data/animal_candidates.json")

output_path.parent.mkdir(exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

print(f"\nFound {len(animal_labels)} possible animal labels.")
print(f"Saved candidates to {output_path}")
