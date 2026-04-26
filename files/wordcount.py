"""
wordcount.py

Word Count 4.0 - Main Script

Counts how many times a word (or two-word phrase) appears in a file or
every file in a directory. Asks the user for input interactively.
Results are printed to the terminal and saved to wordcount_results.csv.

Usage:
    python wordcount.py
    python wordcount.py <word> <file_or_directory> <y_or_n_for_case_sensitive>
"""

import os
import sys

# Import our helper functions from the separate module
from wc_helpers import count_word_in_file, count_word_in_directory


# -------------------------
# HELPER: Print directory info
# -------------------------

def show_directory_info():
    """Print the current working directory and its contents to help the user."""
    cwd = os.getcwd()
    print(f"\nCurrent working directory: {cwd}")
    print("Contents:")
    for item in os.listdir(cwd):
        print(f"  {item}")
    print()


# -------------------------
# HELPER: Get a valid path from the user
# -------------------------

def get_valid_path() -> str:
    """
    Repeatedly ask the user for a file or directory path until they provide one that exists.

    Returns:
        str: A valid path to a file or directory.
    """
    while True:
        show_directory_info()
        path = input("Enter the path to a file or directory: ").strip()
        if os.path.isfile(path) or os.path.isdir(path):
            return path
        else:
            print(f"  ERROR: '{path}' was not found. Please try again.\n")


# -------------------------
# HELPER: Get a valid word/phrase from the user
# -------------------------

def get_valid_word() -> str:
    """
    Ask the user for a word or two-word phrase to search.
    Raises an error if the user enters more than two words.

    Returns:
        str: A one- or two-word search term.
    """
    word = input("Enter the word (or two-word phrase) to count: ").strip()
    if len(word.split()) > 2:
        raise ValueError(
            f"ERROR: '{word}' is more than two words. "
            "Please search for a single word or a two-word phrase only."
        )
    return word


# -------------------------
# HELPER: Get case sensitivity preference
# -------------------------

def get_case_sensitive() -> bool:
    """
    Ask the user whether the search should be case-sensitive.

    Returns:
        bool: True if case-sensitive, False if case-insensitive.
    """
    while True:
        answer = input("Case-sensitive search? (y/n): ").strip().lower()
        if answer == "y":
            return True
        elif answer == "n":
            return False
        else:
            print("  Please enter 'y' or 'n'.")


# -------------------------
# HELPER: Print and save results
# -------------------------

def print_result(result: dict):
    """Print a single result dictionary to the terminal in a readable format."""
    print(
        f"  The word '{result['word']}' was found "
        f"{result['count']} time(s) in: {result['filename']}"
    )


def save_results_to_csv(results: list, dirpath: str):
    """
    Append a list of results to wordcount_results.csv in CSV format.

    Arguments:
        results (list): List of result dictionaries.
        dirpath (str): The directory or file path the user searched.
    """
    with open("wordcount_results.csv", "a") as csv_file:
        for result in results:
            row = f"{result['word']},{dirpath},{result['filename']},{result['count']}\n"
            csv_file.write(row)
    print("\n  Results appended to wordcount_results.csv")


# -------------------------
# MAIN PROGRAM
# -------------------------

def main():
    """Run the Word Count 4.0 program."""

    print("=== Word Count 4.0 ===\n")

    # --- Check for command-line arguments (Feature 16 / PATT 4.6) ---
    if len(sys.argv) == 4:
        word = sys.argv[1]
        path = sys.argv[2]
        case_input = sys.argv[3].strip().lower()
        case_sensitive = case_input == "y"

        # Validate word length
        if len(word.split()) > 2:
            raise ValueError(
                f"ERROR: '{word}' is more than two words. "
                "Only single words or two-word phrases are allowed."
            )

        # Validate path
        if not (os.path.isfile(path) or os.path.isdir(path)):
            print(f"ERROR: '{path}' is not a valid file or directory.")
            sys.exit(1)

        print(f"Using command-line arguments: word='{word}', path='{path}', case_sensitive={case_sensitive}")

    else:
        # --- Interactive input ---
        word = get_valid_word()
        path = get_valid_path()
        case_sensitive = get_case_sensitive()

    # --- Keep searching until user wants to stop ---
    keep_going = True
    while keep_going:

        print(f"\nSearching for '{word}' in: {path}\n")

        # --- Count the word in a file or directory ---
        if os.path.isfile(path):
            results = [count_word_in_file(path, word, case_sensitive)]
        else:
            results = count_word_in_directory(path, word, case_sensitive)

        # --- Print results ---
        for result in results:
            print_result(result)

        # --- Save results to CSV ---
        save_results_to_csv(results, path)

        # --- Ask if user wants to search again ---
        again = input("\nSearch again? (y/n): ").strip().lower()
        if again != "y":
            keep_going = False
        else:
            # Get new inputs for the next search
            word = get_valid_word()
            path = get_valid_path()
            case_sensitive = get_case_sensitive()

    print("\nGoodbye!")


# --- Run the program ---
main()
