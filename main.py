"""A Dog's One-Line Yelp Review — draft, critique, revise.

Candidates considered:
1. "★★★★★ Great smells, snacks fell on the floor, would visit again."
   Critique: this was V1, actually written and run (64 chars). It is
   pleasant and completely generic — any pet, any place, no turn, and
   five stars leave the dog nothing to complain about. A Yelp review
   with no grievance is just an advertisement.
2. "★☆☆☆☆ The vet smelled like fear and nobody offered me a treat."
   Critique: dog logic is present (smell first), but the vet joke is
   the first one every entrant reaches for, and it ends flat.
3. "★★★★★ The mailman works here and everyone acts like that's fine."
   Critique: funnier, and the doorbell enemy is the right territory,
   but it skips the smells/snacks evidence a dog would actually
   review, so the punchline arrives unearned.
4. Review home itself: dropped food, familiar smells, the daily
   doorbell enemy, and the one withheld star explained by the humans
   refusing to let the dog deal with him.
   Critique: this stacks dog priorities in dog order (food, smell,
   threat) before the turn, and the missing fifth star becomes the
   joke's engine — the review is glowing except for the one job the
   dog is not allowed to do.

Final keeps candidate 4: four stars, not five, because the grievance
has to cost something, and "handle him" lands harder than "bark at
him" — the dog is not noisy, the dog is professional and being held
back. One line, well under the 200-character gate.

Revision round (re-read cold): that final reads like a list a human
wrote for a dog — "food drops regularly, it smells like my humans"
is evidence, not voice, and "handle him" is vague about what the
dog actually did wrong. A real Yelp grievance is specific and
unfair: the humans cause the incident, then punish the reviewer.
So: concrete perks first (floor snacks, couch ownership), then the
injustice — they invite the mailman daily, then punish ME for
barking. The capitalised ME is the dog's indignation doing the work
"yet nobody will let me" only described.

Second pass on that revision: "daily ... every day" repeats, and
"invite the mailman over" is wrong — he never comes in, he comes
to OUR door, which is exactly the territorial insult. Dropping the
first "daily" and fixing the door makes the grievance precise.
"""

import os

LINE = (
    "★★★★☆ Floor snacks, the couch is mine, humans smell right. "
    "Docked one star: they invite the mailman to our door every "
    "day, then punish ME for barking."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
