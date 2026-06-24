import os
import hashlib

def get_hash(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

folder = input("Введи путь к папке: ")

all_files = []

for name in os.listdir(folder):
    full_path = os.path.join(folder, name)
    if os.path.isfile(full_path):
        all_files.append(full_path)

print(f"\nНайдено файлов: {len(all_files)}")
for f in all_files:
    print(" -", f)

#поиск дубликатов
print("\n--- Дубликаты ---")
hashes = {}
for f in all_files:
    h = get_hash(f)
    if h in hashes:
        print(f"Дубликат: {f}  ==  {hashes[h]}")
    else:
        hashes[h] = f

#поиск резервных копий
print("\n--- Резервные копии ---")
keywords = ["backup", "copy", "копия"]
found = False
for f in all_files:
    name = os.path.basename(f).lower()
    for kw in keywords:
        if kw in name:
            print("Резервная копия:", f)
            found = True
            break

if not found:
    print("Резервных копий не найдено")