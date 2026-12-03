import string


def word_freq(text):
    # 1. Convert everything to lowercase
    text = text.lower()

    # 2. Build a new string without punctuation
    clean_text = ""
    for char in text:
        if char not in string.punctuation:
            clean_text += char

    # 3. Split into words and count each one
    counts = {}
    for word in clean_text.split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts



def top_k(items: list, k: int) -> list:
    # Return the k most frequent items using sorted(..., key=...)
    # Handle ties and boundary values of k without crashing
    if k <= 0:
        return []

    counts = {}
    for item in items:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1

    ranked = sorted(counts.keys(), key = lambda x: counts[x], reverse= True)
    return ranked[:k]


def unique_keep_order(xs: list) -> list:
    # Return a list with duplicates removed while preserving original order
    # Use a set to track seen items
    seen = set()   # Tracks what we have already seen
    result = []    # Stores unique items in their original order

    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)

    return result


def even_squares() -> list[int]:
    # One list comprehension that squares the even numbers in 1..20
    squares = [x ** 2 for x in range(1, 21) if x % 2 == 0]
    return squares


def word_lengths(words: list[str]) -> dict[str, int]:
    # One dict comprehension mapping each word to its character length
    length = {word: len(word) for word in words}

    return length


if __name__ == "__main__":
    # Add your assert tests below, including a real paragraph from an article
    # 1. word_freq tests
    assert word_freq("") == {}
    assert word_freq("!?,.;:") == {}
    assert word_freq("Data, data! DATA?") == {"data": 3}

    article = (
        "Evolutionary algorithms solve hard optimization problems by maintaining a population "
        "of candidate solutions. In each generation, good solutions are selected and combined "
        "to create new candidate solutions! Over time, the population evolves toward better "
        "and better optimization results."
    )
    freqs = word_freq(article)
    assert freqs["solutions"] == 3
    assert freqs["optimization"] == 2
    assert freqs["population"] == 2
    assert freqs["candidate"] == 2
    assert freqs["algorithms"] == 1
    assert len(freqs) == 31

    # 2. top_k tests (including boundary k values and ties)
    assert top_k([], 3) == []
    assert top_k(["a", "b"], 0) == []
    assert top_k(["a", "b"], -2) == []
    assert top_k(["a", "b", "a", "c", "a", "b"], 2) == ["a", "b"]
    assert top_k(["x", "y", "x"], 10) == ["x", "y"]

    tied = top_k(["apple", "banana", "cherry"], 2)
    assert len(tied) == 2 and set(tied).issubset({"apple", "banana", "cherry"})

    # 3. unique_keep_order tests
    assert unique_keep_order([]) == []
    assert unique_keep_order([7, 7, 7]) == [7]
    assert unique_keep_order([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]
    assert unique_keep_order(["b", "a", "b", "c"]) == ["b", "a", "c"]

    # 4. even_squares tests
    assert even_squares() == [4, 16, 36, 64, 100, 144, 196, 256, 324, 400]
    assert len(even_squares()) == 10

    # 5. word_lengths tests
    assert word_lengths([]) == {}
    assert word_lengths(["python", "set", "dict"]) == {"python": 6, "set": 3, "dict": 4}
    assert word_lengths(["code", "code"]) == {"code": 4}

    print("All tests passed!")