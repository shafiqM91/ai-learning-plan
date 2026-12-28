"""Find the right section of notes.md for a question. No internet, no account, no AI model.
   python ask.py "What time do you close?"     ask one question
   python ask.py test                          score all the questions in questions.csv"""
import csv, math, pathlib, re, sys

HERE = pathlib.Path(__file__).parent

# CHANGE 1: words to ignore, because they appear everywhere. Example: {"the", "is", "do"}
IGNORE = set()
# CHANGE 2: words that mean the same thing. Example: {"holiday": "leave"}
SAME = {}
# CHANGE 3: below this score, say "I don't know". Try 1, 2, 3
MINIMUM = 0


def words(text):
    found = re.findall(r"[a-z0-9]+", text.lower())
    return [SAME.get(w, w) for w in found if w not in IGNORE]


def load():
    text = (HERE / "notes.md").read_text(encoding="utf-8")
    return [(p.split("\n", 1)[0].strip(), p) for p in text.split("\n## ")[1:]]


def ask(question, sections):
    """Give each section points for shared words. A rare word earns more than a common one."""
    pages = {name: set(words(text)) for name, text in sections}
    scores = {}
    for name, page in pages.items():
        score = 0
        for w in set(words(question)):
            if w in page:
                seen_in = sum(w in p for p in pages.values())
                score += math.log(1 + len(pages) / seen_in)
        scores[name] = score
    best = max(scores, key=scores.get)
    return (best, scores[best]) if scores[best] > MINIMUM else ("NONE", scores[best])


if __name__ == "__main__":
    sections = load()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "test":
        right = total = 0
        with open(HERE / "questions.csv", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                answer, score = ask(row["question"], sections)
                ok = answer == row["right_section"]
                right += ok
                total += 1
                print(f"{'ok   ' if ok else 'WRONG'} {score:4.1f}  {row['question']}  ->  {answer}"
                      + ("" if ok else f"  (should be {row['right_section']})"))
        print(f"\n{right} of {total} right")
    else:
        name, score = ask(" ".join(sys.argv[1:]), sections)
        print("I don't know. The notes don't cover it." if name == "NONE" else f"{dict(sections)[name]}\n(source: {name}, score {score:.1f})")
