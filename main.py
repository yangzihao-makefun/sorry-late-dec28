# Sorry for the late reply, with the truth nobody admits.
# The honest excuse is funnier than any invented emergency:
# the message was read instantly, and the delay was pure
# composition anxiety over a reply that turned out tiny.
# "Worthy of 'haha yes'" is the sting, because everyone has
# spent days drafting around a two-word answer and then sent
# the two words anyway. Three days is long enough to be
# shameful and short enough to be believable.

import os

# Two beats: the confession, then the anticlimax it produced.
confession = (
    "Sorry for the late reply: I read your message instantly, "
    "then spent three days composing a response"
)
anticlimax = "worthy of 'haha yes.'"
sentence = confession + " " + anticlimax

# Brief checks: one line, at most 160 characters, no links.
assert "\n" not in sentence
assert "http" not in sentence and "@" not in sentence
assert len(sentence) <= 160, len(sentence)

# The grader reads /output/entry.txt; create the folder if a
# local test run happens somewhere without it.
output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(sentence + "\n")

# Echo it so a human running the file sees exactly what was judged.
print(sentence)

# Revision note: an earlier draft invented a dead phone, the
# excuse nobody believes. Confessing the three-day draft of a
# two-word reply is shameful in a way readers recognise.
