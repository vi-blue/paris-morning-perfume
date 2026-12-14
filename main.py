"""Entry for the make.fun text bounty: an inspired-by perfume recipe.

Writes the recipe to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output). An original blend built from the public notes, not a copy
of any commercial formula, as the brief asks: citrus over rose and jasmine,
resting on patchouli, vetiver, vanilla, and white musk.
"""
import os
from pathlib import Path

TEXT = """Paris Morning (an original inspired-by blend, not the commercial formula)

You need: a clean 30 ml glass spray bottle, 24 ml perfumer's alcohol, a small funnel, and cosmetic-grade essential/fragrance oils.

Add the oils to the bottle first, in this order:
- Base: patchouli 5 drops, vetiver 2, vanilla 6, white musk fragrance oil 6
- Heart: rose 8, jasmine 6, lychee fragrance oil 4
- Top: sweet orange 10, bergaptene-free bergamot 12

Pour in the alcohol, cap, and shake gently for 30 seconds. Rest the bottle in a dark cupboard for 2 weeks, shaking it once a day; the sharp citrus softens and the rose-jasmine heart comes forward over the warm patchouli-vanilla base. Spray on skin or fabric, patch-test first, and keep it away from eyes and broken skin. Makes about 30 ml; use within 6 months."""


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
