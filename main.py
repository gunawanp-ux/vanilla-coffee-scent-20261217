"""Luxury vanilla-coffee room scent recipe (<=800 chars)."""
import os

ENTRY = """Vanilla-Coffee Room Scent (stovetop simmer, room only)
You need: 500ml water, 3 tbsp whole coffee beans lightly cracked, 1 tsp vanilla extract, 1 cinnamon stick, 2 tbsp brown sugar, peel of 1/2 orange, a pinch of salt.
1) Add everything to a small pan and bring just to a simmer \u2014 never a rolling boil, which turns coffee bitter.
2) Lowest heat, lid ajar, simmer 20-30 minutes; top up with 100ml hot water if it drops by half.
3) Switch off and leave the pan in the room 15 minutes as it cools. Strain, refrigerate the liquid, re-simmer once tomorrow.
Scent: warm espresso softened by vanilla bean and caramelised sugar, orange peel lifting it like a hotel lobby at dusk.
Room scent only \u2014 do not apply to skin. No flammable solvents used; never leave the pan unattended."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
