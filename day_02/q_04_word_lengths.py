words = ["python", "is", "fast", "enough"]
if not words:
    print("No words.")
else:
    for item in words:
        print(f"{item} -> {len(item)}")

    # Extension 1: Print the longest word without using 'max()'.
    longest_word = ""
    longest_len = 0
    for item in words:
        if len(item) > len(
            longest_word
        ):  # If it is a tie, the first appearing word with longest characters wins.
            longest_word = item
            longest_len = len(item)
    print(f"Longest Word: {longest_word} ({longest_len})")

    # Extension 2: Count words longer than 3 characters and print the result.

    count = 0
    for item in words:
        if len(item) > 3:
            count += 1
    print(f"Words longer than 3 characters: {count}")

    # Extension 3: Enumerate
    for index, word in enumerate(words, 1):
        print(f"{index}. {word} ({len(word)})")
