from transformers import pipeline
from PIL import Image

MODEL_NAME = "google/vit-base-patch16-224"

print("Loading AI model...")

classifier = pipeline(
    "image-classification",
    model=MODEL_NAME
)

print("Model loaded successfully!")

# Change this to your image filename
image = Image.open("animal.jpg")

results = classifier(image)

print("\nAnimal identification results:")

for result in results[:5]:
    print(
        result["label"],
        "-",
        round(result["score"] * 100, 2),
        "%"
    )
