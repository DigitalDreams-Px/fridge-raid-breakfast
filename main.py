"""Fridge Raid Breakfast: writes one 10-minute, high-protein student
breakfast recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Recipe: a one-pan cheesy egg scramble with spinach and baked beans,
served on buttered toast. Everything comes from a basic student fridge,
costs about $2 a serve, and uses one pan and a hob.
"""

import os

RECIPE = """One-Pan Cheesy Egg & Bean Brekkie Toast

A 10-minute, high-protein breakfast: fluffy eggs, melted cheese and
baked beans piled on hot buttered toast.

Ingredients (1 serving):
- 2 eggs
- 1/2 cup baked beans (from a tin)
- 1 handful frozen spinach (40 g)
- 30 g grated cheddar
- 2 slices bread
- 1 tsp butter, plus a little for the toast
- Salt, pepper and hot sauce, to taste

Steps:
1. Melt the butter in a pan over medium heat. Add the spinach and cook
2 minutes until wilted and dry.
2. Crack in the eggs, season, and scramble gently for 2 minutes until
just set and creamy.
3. Stir in the cheddar until melted, then spoon the eggs onto a plate.
4. Warm the beans in the same pan for 1 minute. Toast the bread
while the eggs cook, and butter it.
5. Pile beans and cheesy eggs onto the toast, add hot sauce, and eat
while the cheese is still melty.

Protein: about 28 g per serving. Cost: about $2. Time: 10 minutes.
One pan, one hob.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(RECIPE, end="")
print("---")
print(f"chars: {len(RECIPE)}")
