#!/usr/bin/env python3
"""Write a deterministic, original DIY fragrance formula inspired by Santal 33."""

from pathlib import Path

TOP = {
    "Bergamot oil": 1.60,
    "Cardamom oil": 0.35,
    "Pink pepper extract": 0.45,
}

HEART = {
    "Iris (orris) absolute": 0.65,
    "Violet leaf absolute": 0.40,
}

BASE = {
    "Sandalwood (Santalum album) oil": 2.60,
    "Virginia cedarwood oil": 1.40,
    "Leather accord": 1.10,
    "Ambroxan": 0.75,
    "Vetiver oil": 0.70,
}

TOP_TOTAL = round(sum(TOP.values()), 2)
HEART_TOTAL = round(sum(HEART.values()), 2)
BASE_TOTAL = round(sum(BASE.values()), 2)
CONCENTRATE = round(TOP_TOTAL + HEART_TOTAL + BASE_TOTAL, 2)
ALCOHOL = 40.00
TOTAL = round(CONCENTRATE + ALCOHOL, 2)

assert TOP_TOTAL == 2.40
assert HEART_TOTAL == 1.05
assert BASE_TOTAL == 6.55
assert CONCENTRATE == 10.00
assert TOTAL == 50.00


def note_lines(title, notes, subtotal):
    lines = [f"{title} - {subtotal:.2f} g of concentrate"]
    lines.extend(f"- {name}: {amount:.2f} g" for name, amount in notes.items())
    return lines


FORMULA = "\n".join(
    [
        "Creamy Sandal, Iris & Leather",
        "An original DIY fragrance inspired by the style of Santal 33. This is not a copy or replica and uses no commercial perfume.",
        "",
        "SCENT PROFILE",
        "A bright, creamy opening of bergamot and cardamom with a dry pink-pepper lift; a soft iris-and-violet heart; and a warm sandalwood-cedar base with leather and a clean ambroxan trail.",
        "",
        "BATCH",
        f"Total batch: {TOTAL:.2f} g",
        f"Fragrance concentrate: {CONCENTRATE:.2f} g (20.0% w/w)",
        "Perfumer alcohol (95-96% ethanol): 40.00 g",
        "Dilution: 20% concentrate / 80% alcohol",
        f"Check: {CONCENTRATE:.2f} g concentrate + {ALCOHOL:.2f} g alcohol = {TOTAL:.2f} g total.",
        "",
        *note_lines("TOP NOTES", TOP, TOP_TOTAL),
        "",
        *note_lines("HEART NOTES", HEART, HEART_TOTAL),
        "",
        *note_lines("BASE NOTES", BASE, BASE_TOTAL),
        "",
        f"Concentrate check: {TOP_TOTAL:.2f} + {HEART_TOTAL:.2f} + {BASE_TOTAL:.2f} = {CONCENTRATE:.2f} g.",
        "",
        "MIXING",
        "1. Use a clean 25 mL glass vial or glass beaker. Weigh the base notes first, then the heart, then the top notes, into a small glass mixing vessel.",
        "2. Add the 40.00 g of perfumer alcohol, cap the vessel, and swirl gently for 2 minutes. Avoid shaking, which can add air and cloud the blend.",
        "3. Let the mixture stand 24 hours at room temperature before maceration.",
        "",
        "MACERATION",
        "Macerate for 3 weeks in a cool, dark place at about 18-22 C. Swirl gently once daily for the first 72 hours, then leave it undisturbed. If the blend looks cloudy, filter it through a 0.2 micrometer syringe filter. Rest it another 7 days, then bottle it in a dark glass bottle. Minimum total aging: 4 weeks.",
        "",
        "SAFETY AND PATCH TEST",
        "Fragrance can irritate sensitive skin. Make a patch-test dilution of 1 part concentrate to 9 parts alcohol (1:10). Apply a small amount to the inner forearm, cover it with a bandage, and wait 24-48 hours. Stop and wash with soap and water if redness, itching, swelling, or burning appears; seek medical advice if irritation persists. Avoid eyes, lips, and broken skin. Do not spray on the face and do not use undiluted. Keep out of reach of children and pets, store cool and dark, and follow local regulations. Use only the intended cosmetic amount.",
        "",
    ]
)


def main() -> None:
    if not 300 <= len(FORMULA) <= 4000:
        raise ValueError("formula length outside contract")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(FORMULA, encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
