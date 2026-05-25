import json
import os
from analyse_chain_samples import START_INDEX
# ===== CONFIG =====
# ===== CHANGE FOR EACH SAMPLE =====
SAMPLE_INDEX = START_INDEX
REJECTION_REASON = "No canonical Pandas chained indexing detected"
NOTES = ("The sample doesn't contain CIDX Strict Pandas chained indexing")

# ===== KEEP SAME =====
SMELL_TYPE = "Chain Indexing"
ORIGINAL_CODE_PATH = "workflow/original_code.py"
OUTPUT_JSON_PATH = "outputs/rejectedCIDXStrict_dataset.json"

# ===== LOAD CODE =====

with open(ORIGINAL_CODE_PATH, "r", encoding="utf-8") as f:
    code_snippet = f.read()

# ===== BUILD ENTRY =====

entry = { #type:ignore
    "id": SAMPLE_INDEX,

    "smell_type": SMELL_TYPE,

    "rejection_reason": REJECTION_REASON,

    "code_snippet": code_snippet,

    "notes": NOTES
}

# ===== LOAD EXISTING DATASET =====

if os.path.exists(OUTPUT_JSON_PATH):

    with open(OUTPUT_JSON_PATH, "r", encoding="utf-8") as f:
        dataset = json.load(f)

        if not isinstance(dataset, list):
            dataset = [dataset]

else:
    dataset = []
existing_ids = [item.get("id") for item in dataset] # type: ignore

if SAMPLE_INDEX in existing_ids:
    print(f"WARNING: ID {SAMPLE_INDEX} already exists!")
    raise ValueError(f"Duplicate ID {SAMPLE_INDEX} found. Please use a unique ID for each entry.")
    
# ===== APPEND ENTRY =====
else: dataset.append(entry) #type:ignore

# ===== SAVE =====

with open(OUTPUT_JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=4)

print("\nRejected sample appended successfully. \n SAMPLE NUMBER: ", START_INDEX,"\n outputs/rejectedCIDXStrict_dataset.json")