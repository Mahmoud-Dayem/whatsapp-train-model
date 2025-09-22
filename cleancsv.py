import pandas as pd
import re

df = pd.read_csv("maintenance_cases.csv", header=None, names=["raw"])

cleaned = []
for row in df["raw"]:
    txt = str(row).strip()
    # skip empty, image, document, video omitted lines
    if not txt:
        continue
    if "omitted" in txt.lower() or "document omitted" in txt.lower():
        continue
    if re.match(r'^\[?\d{1,2}/\d{1,2}/\d{2,4}', txt):  # WhatsApp timestamp line
        continue
    if "shift" in txt.lower() and len(txt.split()) <= 3:
        continue
    # everything else is considered a maintenance note
    cleaned.append(txt)

clean_df = pd.DataFrame(cleaned, columns=["note"])
clean_df.to_csv("maintenance_notes_clean.csv", index=False)
print(f"Saved {len(clean_df)} clean maintenance notes.")
