"""
wc_helpers.py

A helper module for the Word Count 4.0 program.
Contains reusable functions for counting words in files and directories.
"""

import os


def count_word_in_text(text: str, word: str, case_sensitive: bool) -> int:
    """
    Count how many times a word (or two-word phrase) appears in a string.

    Arguments:
        text (str): The full text to search through.
        word (str): The word or phrase to count.
        case_sensitive (bool): If False, ignores capitalization when counting.

    Returns:
        int: The number of times the word/phrase was found.

    Tests:
    # count_word_in_text("The cat sat on the mat", "the", False) -> 2
    # count_word_in_text("The cat sat on the mat", "the", True)  -> 1
    # count_word_in_text("spam spam spam", "spam", True)         -> 3
    # count_word_in_text("Hello world", "hello world", False)    -> 1
    """
    if not case_sensitive:
        text = text.lower()
        word = word.lower()
    return text.split().count(word) if len(word.split()) == 1 else text.count(word)


def count_word_in_file(filepath: str, word: str, case_sensitive: bool) -> dict:
    """
    Open a single file and count occurrences of a word in it.

    Arguments:
        filepath (str): Path to the file to search.
        word (str): The word or phrase to count.
        case_sensitive (bool): If False, ignores capitalization.

    Returns:
        dict: A dictionary with keys 'filepath', 'filename', 'word', 'count'.

    Tests:
    # count_word_in_file("myfile.txt", "spam", False)
    #   -> {'filepath': 'myfile.txt', 'filename': 'myfile.txt', 'word': 'spam', 'count': <number>}
    """
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    count = count_word_in_text(text, word, case_sensitive)
    filename = os.path.basename(filepath)

    return {
        "filepath": filepath,
        "filename": filename,
        "word": word,
        "count": count
    }


def count_word_in_directory(dirpath: str, word: str, case_sensitive: bool) -> list:
    """
    Count occurrences of a word in every file inside a directory.

    Arguments:
        dirpath (str): Path to the directory to search.
        word (str): The word or phrase to count.
        case_sensitive (bool): If False, ignores capitalization.

    Returns:
        list: A list of result dictionaries (one per file), each with keys
              'filepath', 'filename', 'word', 'count'.

    Tests:
    # count_word_in_directory("my_folder", "spam", False)
    #   -> [{'filepath': ..., 'filename': ..., 'word': 'spam', 'count': ...}, ...]
    """
    results = []
    for entry in os.listdir(dirpath):
        full_path = os.path.join(dirpath, entry)
        if os.path.isfile(full_path):
            result = count_word_in_file(full_path, word, case_sensitive)
            results.append(result)
    return results
