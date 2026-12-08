import os

# Entry for make.fun: The GPS Has No Idea Where You Are.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Recalculating — in 400 metres, turn left into the lake; I mean, the scenic route. Your destination is behind you now. It always was."
# 132 characters — inside the 1–200 character gate. One sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
