"""Wi-Fi password punchline: the password is a love confession you type to a router.

Round 2 fix: mechanism changed from strangers-on-the-network to the password
itself as the hinge -- a love confession typed 214 times and never meant.
"""
import os

LINE = "My Wi-Fi password is 'ILoveYou'. I've typed it 214 times since March and never once meant it."

def main():
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
