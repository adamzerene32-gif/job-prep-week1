def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()
def count_words(text):
    counts = {}
    for raw in text.split():
        word = raw.strip(".,!?").lower()
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts

def write_report(counts, path):
    ordered = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    with open(path, "w", encoding="utf-8") as f:
        for word, count in ordered:
            f.write(f"{word}: {count}\n")

assert count_words("a b a") == {"a": 2, "b": 1}
assert count_words("Python, python!") == {"python": 2}
assert count_words("") == {}
print("count_words tests passed")

if __name__ == "__main__":
    try:
        text = read_text("sample.txt")
    except FileNotFoundError:
        print("sample.txt not found")
    else:
        counts = count_words(text)
        write_report(counts, "report.txt")
        print("report written")
