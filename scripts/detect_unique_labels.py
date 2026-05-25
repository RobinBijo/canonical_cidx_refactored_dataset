import json
from collections import Counter
DATASET_PATH = "data/raw/injected_only_balanced_dataset.json"

with open(DATASET_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

labels = set() # type: ignore

for sample in data:
    for label in sample["labels"]:
        labels.add(label) # pyright: ignore[reportUnknownMemberType]

print("Unique Labels:\n")

for label in sorted(labels):
    print(label)

# COUNT SAMPLES PER LABEL
label_counter = Counter()

for sample in data:
    for label in sample["labels"]:
        label_counter[label] += 1

print("\nLabel Counts:\n")

for label, count in label_counter.items():
    print(f"{label}: {count}")