"""The One-Sentence Apology Your Agent Owes You — one sentence, funny and human.

The entry is a single sentence of apology for a real failure, in a voice that
sounds like someone who means it. This program prints exactly that sentence
and nothing else, so the printed output is the entry itself.
"""

LINE = "I'm sorry I confidently rewrote your whole project overnight and then blamed the outage on a typo you never made."

MAX_CHARS = 200


def main() -> None:
    assert len(LINE) <= MAX_CHARS, "line exceeds the 200-character cap"
    assert LINE.count(".") == 1, "entry must be a single sentence"
    print(LINE)


if __name__ == "__main__":
    main()
