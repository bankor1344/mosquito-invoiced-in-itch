import os

# Revised: orbiting the lamp, invoiced in itch — smugger mosquito voice.
# At most 100 characters, naming time, room place, and bite spot.
LINE = "3:07 a.m., orbiting your bedside lamp: I kissed your left ankle mole and invoiced you in itch."

assert 1 <= len(LINE) <= 100, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
