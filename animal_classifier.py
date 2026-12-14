
import json
from pathlib import Path
from transformers import pipeline

MODEL_NAME = "google/vit-base-patch16-224"

classifier = None
animal_database = None


def load_model():
    global classifier

    if classifier is None:
        classifier = pipeline(
            "image-classification",
            model=MODEL_NAME
        )

    return classifier


def load_animal_database():
    global animal_database

    if animal_database is None:
        database_path = (
            Path(__file__).parent
            / "data"
            / "animal_categories.json"
        )

        with open(database_path, "r", encoding="utf-8") as file:
            animal_database = json.load(file)

    return animal_database


def identify_animal(image):
    model = load_model()
    database = load_animal_database()

    image = image.convert("RGB")

    results = model(image, top_k=1000)

    animal_matches = []

    label_lookup = {
        animal["model_label"]: animal
        for animal in database["categories"]
        if animal["supported_by_current_model"]
        and animal["model_label"]
    }

    for result in results:
        label = result["label"]

        if label in label_lookup:
            animal = label_lookup[label]

            animal_matches.append({
                "name": animal["name"],
                "scientific_name": animal["scientific_name"],
                "score": result["score"]
            })

    # Reject predictions that are too uncertain
    MINIMUM_SCORE = 0.05

    animal_matches = [
        animal for animal in animal_matches
        if animal["score"] >= MINIMUM_SCORE
    ]

    return animal_matches[:3]
