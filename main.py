import os

line = "Dear, I finally learned to text. Grandpa says hi — he has been reading this over my shoulder for 10 minutes."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
