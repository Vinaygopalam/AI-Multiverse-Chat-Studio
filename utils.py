def estimate_tokens(text):
    return max(1, len(text) // 4)


def count_words(text):
    return len(text.split())