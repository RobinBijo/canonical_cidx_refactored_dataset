import json

DATASET_PATH = "data/processed/chain_indexing_dataset.json"
OUTPUT_CODE_PATH = "workflow/original_code.py"

# ===== LOAD DATASET =====
with open(DATASET_PATH, "r", encoding="utf-8") as f:
    chain_samples = json.load(f)

# ===== CONFIGURATION =====
START_INDEX = 160
END_INDEX = START_INDEX + 1

if __name__ == "__main__":

    print("=" * 100)

    # ===== CLEAR OUTPUT FILE =====
    with open(OUTPUT_CODE_PATH, "w", encoding="utf-8") as output_file:

        # ===== DISPLAY SAMPLES =====
        for i, sample in enumerate(
            chain_samples[START_INDEX:END_INDEX],
            start=START_INDEX
        ):

            code = sample["code"]

            print(f"\nSAMPLE INDEX: {i}")

            # ===== FORMATTED CODE =====
            print("\nFORMATTED CODE:\n")
            print(code)

            # ===== WRITE TO FILE =====
            output_file.write(code)
            print("\n" + "-" * 100)