import json
import os

# ===== CONFIG =====
# ===== CHANGE FOR EACH ENTRY =====

AMBIGUITY_REASON = "Framework tensor access pattern"
POTENTIAL_SMELLY_LINES = [18]

NOTES = ("Only single level tensor indexing is present and no meaningful chained indexing exists")
# ===== LEAVE THESE AS IT IS =====
SMELL_TYPE = "Chain Indexing"
ORIGINAL_CODE_PATH = "workflow/original_code.py"
OUTPUT_JSON_PATH = "outputs/ambiguous_chain_samples.json"

# ===== LOAD CODE =====

with open(ORIGINAL_CODE_PATH, "r", encoding="utf-8") as f:
    code_snippet = f.read()

# ===== BUILD ENTRY =====

entry = { # type: ignore
    

    "smell_type": SMELL_TYPE,

    "ambiguity_reason": AMBIGUITY_REASON,

    "potential_smelly_lines": POTENTIAL_SMELLY_LINES,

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

# ===== APPEND ENTRY =====

dataset.append(entry) # type: ignore

# ===== SAVE =====

with open(OUTPUT_JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=1)

print("\nAmbiguous sample appended successfully.")