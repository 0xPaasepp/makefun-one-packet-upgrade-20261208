#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — writes one vivid sentence to entry.txt.

The upgrade: bloom the instant noodle seasoning in smoking-hot garlic oil
(a tadka-style tempering) until it crackles brick-red, then pour the
fragrant oil back over the noodles. A real chef technique, doable tonight
with what's already in the packet plus oil and garlic — no egg, no cheese,
no chili oil. Pure stdlib, no input, deterministic.
"""
import os

SENTENCE = "Bloom the seasoning with smashed garlic in smoking-hot oil until it crackles brick-red, then pour the fragrant, garlicky oil back over the noodles."

def main():
    # Gate check, same as the scorer's: 1-180 chars, not only whitespace.
    assert 1 <= len(SENTENCE) <= 180, "sentence must be 1-180 chars, got %d" % len(SENTENCE)
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    assert SENTENCE.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print("wrote %d chars to %s" % (len(SENTENCE), path))

if __name__ == "__main__":
    main()
