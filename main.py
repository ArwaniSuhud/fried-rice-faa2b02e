#!/usr/bin/env python3
"""Write one fried rice recipe to /output/entry.txt.

Crispy-Cake Miso Brown-Butter Fried Rice: cold day-old rice pressed
into a golden, crunchy cake in a screaming-hot wok, glazed with a
miso and brown-butter sauce, finished with crumbled salted egg yolk,
charred corn and chilli crisp. Deterministic: every run writes the
exact same bytes. Stdlib only.
"""

import sys

RECIPE = """Crispy-Cake Miso Brown-Butter Fried Rice \u2014 Serves 2, 15 min.
RICE: 3 cups cold day-old rice.
SAUCE: 1 tbsp white miso, 1 tbsp light soy, 1 tsp dark soy, 1 tsp sesame oil, 1/2 tsp sugar.
PROTEIN: 100g diced bacon or chicken; 2 eggs.
VEG: 1/2 cup peas, 1/2 cup charred corn, 2 spring onions, sliced.
AROMATICS: 3 garlic cloves, 1 tsp ginger, 1 tbsp chilli crisp, 1 salted egg yolk, crumbled.
1. Melt 2 tbsp butter in a wok on high; cook 1 min till nutty brown. Add garlic, ginger, chilli crisp; fry 30 sec.
2. Add bacon; fry 2 min till crisp. Push aside; scramble eggs 45 sec on medium-high.
3. Add rice and sauce; toss 2 min on highest heat. Press flat; sear 30 sec each side till golden and crisp.
4. Fold in peas, corn, spring onion, yolk; toss 1 min.
VARIATIONS: Swap bacon for prawns + lime; or go veggie with mushrooms + extra miso.
TIPS: 1) Cold day-old rice keeps grains separate. 2) A screaming-hot wok gives smoky wok hei. 3) Never crowd the pan or rice steams soggy."""


REQUIRED_SECTIONS = ("RICE:", "SAUCE:", "PROTEIN:", "VEG:",
                      "AROMATICS:", "VARIATIONS:", "TIPS:")


def main() -> None:
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = RECIPE
    # Gate: the entry must be UTF-8 text of 1 to 1000 characters,
    # not only white space. Fail hard if it is not.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only white space"
    assert encoded.decode("utf-8") == text, "recipe must be valid UTF-8"
    # Completeness self-check: every required section must be present.
    missing = [s for s in REQUIRED_SECTIONS if s not in text]
    assert not missing, f"recipe missing sections: {missing}"
    with open(destination, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
