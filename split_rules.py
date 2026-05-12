import os

file_path = 'assets/rules_export_text.txt'
output_dir = 'docs/rules'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

sections = [
    (1, 3, "01_INTRO.md"),
    (4, 133, "02_CORE_CONCEPTS.md"),
    (134, 205, "03_DICE_AND_ROLLING.md"),
    (206, 367, "04_MEASUREMENT_AND_MOVEMENT.md"),
    (368, 512, "05_CARDS_AND_CHARACTERISTICS.md"),
    (513, 572, "06_SUPPLY_SYSTEM.md"),
    (573, 905, "07_BATTLEFIELD.md"),
    (906, 1650, "08_GAME_SEQUENCE.md"),
    (1651, 1928, "09_ARMY_BUILDING.md"),
    (1929, 2086, "10_ADVANCED_RULES.md"),
    (2087, 2498, "11_KEYWORD_GLOSSARY.md"),
    (2499, len(lines), "12_QUICK_REFERENCE.md")
]

for start, end, filename in sections:
    section_lines = lines[start-1:end]
    with open(os.path.join(output_dir, filename), 'w', encoding='utf-8') as f:
        f.writelines(section_lines)

print("Split completed successfully.")
