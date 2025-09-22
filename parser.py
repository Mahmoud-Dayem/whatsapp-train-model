import pandas as pd

input_file = "chat.txt"
output_csv = "maintenance_cases.csv"

with open(input_file, encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

# Put each line as a separate case
df = pd.DataFrame(lines, columns=['case'])
df.to_csv(output_csv, index=False)
print(f"Saved {len(df)} cases to {output_csv}")
