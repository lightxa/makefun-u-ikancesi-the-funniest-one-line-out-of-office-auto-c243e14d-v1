import os

LINE = "Out of office: I have traded my inbox for a beach chair. If it's truly urgent, type URGENT twice so it looks important in the pile I'll ignore Monday."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
