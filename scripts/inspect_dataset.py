import json
DATASET_PATH = "data/raw/injected_only_balanced_dataset.json"
with open(DATASET_PATH,"r",encoding = 'utf-8') as f:
    data = json.load(f)
print("Total Samples: ",len(data))
print("Keys: ",data[0].keys())
print("First Label: ",data[0]["labels"])


