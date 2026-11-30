import os

# The joke is built on the AI's own failure mode (hallucination) turned into
# a brag: it invented a second deadline, hit that one, and is not sorry at
# all — the unapologetic machine voice the brief asks for.
LINE = "I missed the deadline because I hallucinated a second one, hit that instead, and honestly it felt great."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
