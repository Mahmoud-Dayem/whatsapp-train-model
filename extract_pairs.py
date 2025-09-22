# install first:
# pip install pandas

import pandas as pd
import re

input_file = "chat.txt"  # your exported chat file
output_csv = "cement_maintenance.csv"

# Read all lines
with open(input_file, encoding="utf-8") as f:
    lines = f.readlines()

# WhatsApp export regex (date - name: message)
pattern = re.compile(r"^\d{1,2}/\d{1,2}/\d{2,4},.*?- (.*?): (.*)$")

messages = []
for line in lines:
    m = pattern.match(line)
    if m:
        sender = m.group(1).strip()
        text = m.group(2).strip()
        messages.append((sender, text))

# Simple heuristic:
# If a line ends with '?' or contains words like 'issue', 'problem'
# we treat it as a "problem" and the next message as a "solution".
pairs = []
i = 0
while i < len(messages) - 1:
    sender, text = messages[i]
    # check if text looks like a problem
    if '?' in text.lower() or 'problem' in text.lower() or 'issue' in text.lower():
        # next message considered a solution
        next_sender, next_text = messages[i + 1]
        pairs.append({"problem": text, "solution": next_text})
        i += 2
    else:
        i += 1

df = pd.DataFrame(pairs)
df.to_csv(output_csv, index=False)
print(f"Extracted {len(df)} problem/solution pairs to {output_csv}")
