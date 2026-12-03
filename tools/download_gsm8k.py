import json
from pathlib import Path

from datasets import load_dataset
from tqdm import tqdm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "raw" / "math"
OUT.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "train": "train",
    "test": "test",
}

for name, split in DATASETS.items():
    output = OUT / f"gsm8k_{name}.jsonl"

    if output.exists():
        print(f"[SKIP] {output.name} уже существует")
        continue

    print(f"\n[DOWNLOAD] GSM8K: {split}")

    dataset = load_dataset(
        "openai/gsm8k",
        "main",
        split=split,
    )

    with output.open("w", encoding="utf-8") as file:
        for item in tqdm(dataset, desc=name):
            file.write(
                json.dumps(item, ensure_ascii=False) + "\n"
            )

    print(f"[SAVED] {output}")

print("\nNEUROCORE: GSM8K DOWNLOAD COMPLETE")
