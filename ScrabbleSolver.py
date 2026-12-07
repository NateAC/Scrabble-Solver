from collections import Counter

TILE_VALUES = {
    "A": 1, "B": 3, "C": 3, "D": 2, "E": 1, "F": 4, "G": 2, "H": 4, "I": 1,
    "J": 8, "K": 5, "L": 1, "M": 3, "N": 1, "O": 1, "P": 3, "Q": 10, "R": 1,
    "S": 1, "T": 1, "U": 1, "V": 4, "W": 4, "X": 8, "Y": 4, "Z": 10,
}


def load_words(path="dictionary.txt"):
    with open(path) as d:
        return [line.strip().upper() for line in d if line.strip()]


def can_make(word, rack):
    """True if the word can be spelled using only the letters in the rack."""
    return not (Counter(word) - Counter(rack))


def score_word(word):
    """Base score: the sum of the tile values (no premium squares)."""
    return sum(TILE_VALUES[letter] for letter in word)


def find_words(words, rack):
    """All playable words as (score, word) pairs, best score first."""
    results = [(score_word(w), w) for w in words if can_make(w, rack)]
    results.sort(key=lambda r: (-r[0], r[1]))
    return results


def main():
    words = load_words()  # load words once
    while True:
        rack = input("Your rack (press Enter to quit): ").strip().upper()
        if not rack:
            break
        results = find_words(words, rack)
        if not results:
            print("No words found.\n")
            continue
        for score, word in results[:15]:
            print(f"{score:>3}  {word}")
        print(f"({len(results)} words found)\n")


if __name__ == "__main__":
    main()