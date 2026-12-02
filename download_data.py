from pathlib import Path
import kagglehub

# Download BTS dataset
dataset_path = kagglehub.dataset_download(
    "kailic/bts-lyrics",
    output_dir="./data/raw"
)

# Display downloaded files
print("Dataset location:", dataset_path)

for file in Path(dataset_path).rglob("*.csv"):
    print(file.name)