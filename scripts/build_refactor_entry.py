import json
import os
import ast

from analyse_chain_samples import START_INDEX

# ===== CONFIG =====
# BE CAREFUL WHILE EDITING THESE VALUES

START_LINE = 8
END_LINE = 10
SMELLY_LINES = [8,10]

SMELL_TYPE = "Chain Indexing"

ORIGINAL_CODE_PATH = "workflow/original_code.py"
REFACTORED_CODE_PATH = "workflow/refactored_code.py"

OUTPUT_JSON_PATH = "outputs/refactoredCIDXStrict_dataset.json"

# ===== LOAD ORIGINAL CODE =====

with open(ORIGINAL_CODE_PATH, "r", encoding="utf-8") as f:
    original_code = f.read()

# ===== LOAD REFACTORED CODE =====

with open(REFACTORED_CODE_PATH, "r", encoding="utf-8") as f:
    refactored_code = f.read()
# ===== REFACTOR CODE PRESENT?====
#Checks if the refactor code is empty if so raise suitable error
if not original_code.strip():
    raise ValueError("The original code snippet is empty. Please ensure that the original code is properly loaded before adding it to the dataset.")
if not refactored_code.strip():
    raise ValueError("The refactored code snippet is empty. Please ensure that the refactored code is properly loaded before adding it to the dataset.")
# ===== SYNTAX VALIDATION =====

try:
    ast.parse(original_code)
    ast.parse(refactored_code)

except SyntaxError as e:
    print(f"Syntax Error Detected: {e}")
    exit()

# ===== BUILD ENTRY =====

entry = { #type: ignore
    "id": START_INDEX,

    "smell_type": SMELL_TYPE,

    "smell_location": {
        "start_line": START_LINE,
        "end_line": END_LINE,
        "smelly_lines": SMELLY_LINES
    },

    "code_smell_code": original_code,

    "refactored_code": refactored_code
}

# ===== LOAD EXISTING DATASET =====

if os.path.exists(OUTPUT_JSON_PATH):

    with open(OUTPUT_JSON_PATH, "r", encoding="utf-8") as f:
        dataset = json.load(f)

else:
    dataset = []

# ===== DUPLICATE ID CHECK =====

existing_ids = [item.get("id") for item in dataset] # type: ignore

if START_INDEX in existing_ids:
    print(f"WARNING: ID {START_INDEX} already exists!")
    exit()
# ===== LINE NUMBER CHECK =====
# If the end line is less than the start line, it's an invalid entry. Raise suitable error.
if END_LINE < START_LINE:
    raise ValueError(f"Invalid line numbers: end_line {END_LINE} is less than start_line {START_LINE}. Please ensure that the line numbers are correct.")
# If the smelly lines are not within the start and end line range, it's an invalid entry. Raise suitable error.
if any(line < START_LINE or line > END_LINE for line in SMELLY_LINES):
    raise ValueError(f"Smelly lines {SMELLY_LINES} are not within the start_line {START_LINE} and end_line {END_LINE} range. Please ensure that the smelly lines are correctly specified.")
# If the smelly lines list is empty, it's an invalid entry. Raise suitable error.
if not SMELLY_LINES:
    raise ValueError("Smelly lines list is empty. Please specify at least one smelly line.")
# If the smelly lines list contains duplicates, it's an invalid entry. Raise suitable error.
if len(SMELLY_LINES) != len(set(SMELLY_LINES)):
    raise ValueError(f"Smelly lines list {SMELLY_LINES} contains duplicates. Please ensure that the smelly lines are unique.")
# If the start line and end line are not present in the smelly lines list, it's an invalid entry. Raise suitable error.
if START_LINE not in SMELLY_LINES:
    raise ValueError(f"Start line {START_LINE} is not present in the smelly lines list {SMELLY_LINES}. Please ensure that the start line is included in the smelly lines.")
if END_LINE not in SMELLY_LINES:
    raise ValueError(f"End line {END_LINE} is not present in the smelly lines list {SMELLY_LINES}. Please ensure that the end line is included in the smelly lines.")
# ===== DUPLICATE ENTRY CHECK =====
# Checks if the refactored code is the same as the original code, which would indicate that no refactoring was done.
# Raise Suitable error
if entry["code_smell_code"] == entry["refactored_code"]:
    raise RuntimeError("The refactored code is identical to the original code. Please ensure that the code has been properly refactored before adding it to the dataset.")
    
# This is a safeguard against accidentally adding entries that haven't been refactored. Will warn the user
if any(entry.get("refactored_code") == item.get("refactored_code") for item in dataset # type: ignore
):
    print(f"WARNING: An entry with the same refactored code already exists. Please ensure that the code has been properly refactored before adding it to the dataset.")
    exit()

# ===== APPEND ENTRY =====

dataset.append(entry) # type: ignore

# ===== SAVE UPDATED DATASET =====

with open(OUTPUT_JSON_PATH, "w", encoding="utf-8") as f:
    json.dump(dataset, f, indent=4)

print(f"Refactored sample appended successfully.\nSample ID {START_INDEX}")