"""Write one Indonesian recipe to /output/entry.txt.

Chosen dish: Nasi Goreng Kampung — blind-ranked 1st of 7
candidates by the local judge screen (9/10).
"""

import os

RECIPE = (
    "NASI GORENG KAMPUNG \u2014 smoky wok-fried rice with "
    "kecap manis, chilli and a fried egg.\n"
    "Ingredients (serves 2): 400 g cold cooked rice (a day "
    "old); 2 eggs; 150 g chicken thigh, diced; 5 shallots; "
    "3 garlic cloves; 2 red chillies; 1 tsp shrimp paste, "
    "toasted; 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp "
    "sugar; 100 g shredded cabbage; 2 spring onions, sliced; "
    "3 tbsp oil; salt; cucumber and tomato to serve.\n"
    "Pound shallots, garlic, chillies and shrimp paste to a "
    "rough paste. Heat oil in a wok until smoking; fry the "
    "chicken 3 minutes until browned. Add the paste, fry 1 "
    "minute until fragrant. Tip in the rice, breaking up "
    "every clump, and toss 3 minutes until coated and a "
    "little charred. Stir in kecap manis, soy and sugar; "
    "fold in cabbage and spring onions for the last minute. "
    "Season.\n"
    "Fry the eggs sunny-side up in a little oil until the "
    "edges lace and crisp. Serve the rice crowned with an "
    "egg, the yolk running into the smoky, sweet-salty "
    "grains, with cucumber and tomato on the side."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


# Gate: entry.txt must be UTF-8 text of 1 to 1000 chars.
if __name__ == "__main__":
    main()
