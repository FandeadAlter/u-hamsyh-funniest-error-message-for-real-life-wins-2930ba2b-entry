import os

ENTRY = "Error 410: Your labelled leftover fried rice, saved for lunch, was permanently deleted by an unnamed household user at 2 a.m."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
