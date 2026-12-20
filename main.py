"""One-packet noodle upgrade: a single-sentence entry.

Draft notes, kept with the code so the reasoning stays visible:

The brief asks for exactly one mouth-watering sentence, at most 180
characters, naming the single best real-world upgrade that turns a
packet of instant noodles into a restaurant-grade bowl. A chef judge
is weighing three things at once: deliciousness, practicality, and
vivid detail. Those three pull in different directions, so the first
job was deciding what "best" means here rather than listing every
topping I happen to like.

Candidate upgrades considered, and why most of them lost:

1. A soft egg, jammy yolk.
   Delicious, yes, and it photographs beautifully. But it asks for a
   second pot or careful timing in the noodle water, it cools the
   bowl if you get it wrong, and on its own it mostly adds richness
   without fixing the flat, salty sameness of packet broth. It also
   feels like the obvious answer everyone else will submit, which is
   a quiet risk in a one-line contest judged on appetite.

2. A knob of butter.
   Very practical, melts instantly, rounds out salt. Rejected because
   butter alone can make instant broth taste greasy rather than
   complex, and the sentence would have almost nothing vivid to say
   beyond "richer". Restaurant-grade implies layers, not just fat.

3. A slice of American cheese.
   A real dorm-room classic, and it does make a glossy sauce. But it
   splits opinion hard, reads as junk-food rather than chef-grade,
   and the flavour goes one-note and plasticky as the bowl cools.
   A chef judge is unlikely to reward it as the single best move.

4. Black garlic oil (mayu).
   Genuinely restaurant-like: dark, toasty, dramatic swirls on the
   surface. It lost on practicality. Most people do not keep mayu at
   home, making it means slowly frying garlic without burning it,
   and buying it is a specialty purchase for one bowl of noodles.
   The brief says real-world, so the upgrade should already be in a
   normal kitchen or one cheap jar away from it.

5. Sesame paste or peanut butter.
   Great for a dan-dan direction, and a spoonful is cheap. The
   problem is texture: it can seize, clump, or turn the broth muddy
   and heavy, and it fights some packet flavours instead of lifting
   all of them. It also needs loosening with hot water first, which
   is a second technique hiding inside a supposedly single upgrade.

6. Fresh herbs, spring onions, or a squeeze of lime.
   Bright and fresh, but they sit on top of the bowl rather than
   transforming it. Herbs wilt, lime can make salty broth taste
   sharper instead of deeper, and neither fixes the thin body of
   the soup. They are finishing touches, not the one genius move.

7. Leftover roast meat, char siu, or frozen dumplings.
   Tasty, but that is adding a second dish, not upgrading the packet.
   It also fails practicality for anyone cooking at midnight with
   only a kettle, which is exactly when instant noodles matter most.

8. Chili crisp.
   This is the winner. One spoonful from a jar that keeps for months
   brings several things at once: chiles for heat and colour, fried
   garlic and shallot for savoury crunch, seasoned oil for gloss and
   body, and in many brands a Sichuan-pepper tingle that makes the
   whole bowl feel alive. It needs no cooking, no timing, and no
   extra pan; you stir it through and the broth changes immediately.
   It works across chicken, beef, mushroom, and plain salt packets
   because it adds contrast instead of competing with one flavour.

Wording decisions for the sentence itself:

- Lead with the action, "Stir in", so the reader is already doing it
  rather than reading a claim about an ingredient in the abstract.
- "Heaping spoonful" signals generosity; a timid teaspoon would not
  transform anything, and the judge should picture abundance.
- A colon lets the second half explain the payoff without starting
  a second sentence, which the one-sentence rule forbids.
- "Crackling chiles, fried garlic and Sichuan-pepper oil" names the
  three sensory hooks in one breath: texture, savouriness, tingle.
- "Salty packet broth" admits the starting point honestly, so the
  contrast with the finished bowl feels earned instead of inflated.
- "Glossy, tingling, restaurant-worthy" ends on appearance, mouth
  feel, and the brief's own standard, in that order.
- Deliberately no brand name: chili crisp is a category anyone can
  buy, and naming one jar would shrink the practicality argument.
- Deliberately no egg, butter, or herbs smuggled in alongside it.
  The brief says single best upgrade, so the sentence commits to
  one jar and one spoon, and lets that confidence carry it.
- Practicality check, said plainly: the jar lives in the cupboard,
  costs little per bowl, needs no fridge space worth mentioning,
  and works with just a kettle at 1 a.m. That is the real-world
  test the fancier candidates kept failing.

Length discipline: the limit is 180 characters, and the target was
to land comfortably under it, around 175 or fewer, so there is no
argument about counting spaces or punctuation. The asserts below
check the hard limit, the single-line rule, and that the entry is
one sentence ending in a full stop, before anything is written.
"""

import os
from pathlib import Path

ENTRY = (
    "Stir in a heaping spoonful of chili crisp: its crackling chiles, "
    "fried garlic and Sichuan-pepper oil turn salty packet broth into "
    "a glossy, tingling, restaurant-worthy bowl."
)


def main() -> None:
    # Hard rules from the brief, checked before writing anything.
    assert len(ENTRY) <= 180, f"entry too long: {len(ENTRY)} characters"
    assert len(ENTRY) <= 175, "aim was to land at 175 characters or fewer"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert ENTRY.endswith("."), "entry must end as a complete sentence"
    assert ENTRY.count(".") == 1, "entry must be one sentence"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
