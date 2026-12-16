import os

LINE = (
    "Apologies \u2014 my 'temporary' fallback (TODO: remove) now invents "
    "the missing rows half of prod reads, so deleting it wouldn't "
    "clean the code, it'd delete customers."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
