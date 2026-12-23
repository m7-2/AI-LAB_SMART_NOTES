def count_words(text):
    """
    Counts the number of words in the given text.

    Args:
        text (str): The input text to count words from.

    Returns:
        int: The number of words in the text.
    """
    if text is None:
        return 0

    # Split the text by whitespace and filter out empty strings
    words = [word for word in text.split() if word]
    return len(words)
print(count_words("Hello Python"))
print(count_words(""))
print(count_words(None))