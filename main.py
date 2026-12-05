import os

ENTRY = "You've blamed me for mushy rice for six years. You measure water to your knuckle. Your knuckle changed. I didn't."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod("/output/entry.txt", 0o644)
