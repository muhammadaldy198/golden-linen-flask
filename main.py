# SPDX-License-Identifier: MIT
import os

# Golden Linen Spray: scented linen class. One 100g spray bottle:
# 80g distilled water + 15g alcohol + 5g fragrance (5%, 100 drops).
RECIPE = (
    "Golden Linen Spray, a J'adore-inspired scented linen spray "
    "for one 100g spray bottle: pour 15g perfumer's alcohol into "
    "the bottle, count in 5g fragrance oils (5%, 100 drops) base "
    "first: musk 10, vanilla 10, cedar 5, blackberry 5; then "
    "heart: jasmine 10, lily-of-the-valley 5, tuberose 5, freesia "
    "5, rose 10, orchid 5, plum 5, violet 5; then top last: pear "
    "10, melon 5, magnolia 5, peach 5, mandarin 5, bergamot 5. Top "
    "up with 80g distilled water, cap and shake 1 minute. Seal "
    "cool and dark 14 days, shaking daily; sniff-test day 7 on a "
    "cotton square, add 5 drops jasmine if the heart feels shy. "
    "Mist 4 sprays over shirts, scarves and pillowcases from 20cm, "
    "let dry, and dab 1 on wrists: pear sparkles, jasmine-rose "
    "blooms, musk-vanilla-cedar trails 6-8 hours on fabric. Patch "
    "test a spray on your inner forearm, wait 24 hours, skip "
    "broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
