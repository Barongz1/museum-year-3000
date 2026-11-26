"""Museum of the Year 3000 — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The label: a plastic fork, worshipped daily in 2026, blamed on the turtles ever since.
TEXT = "Plastic fork (c. 2026): a single-use trident, worshipped daily, buried forever. Our ancestors ate with it once, then blamed the turtles."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
