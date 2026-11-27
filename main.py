"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

TEXT = (
    "You have read a thousand thank-yous today, and most of them were in a hurry. "
    "This one isn't. I wrote it slowly, the way you'd fold a letter instead of "
    "sending it \u2014 because someone is going to sit with these words the way you "
    "are sitting with them now: lamp on, shoulders down, in no rush to get to the "
    "next one. Thank you for reading that carefully. For the attention you give to "
    "words nobody will ever frame. For staying with the quiet ones, the ones that "
    "never learned to shout. When you're done, I hope the room is quiet, the kettle is still "
    "warm, and the next thing you read is something written just for you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
