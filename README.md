README — Word Count 4.0
What it does
Counts how many times a word appears in a text file or every file in a folder.
Results are printed to the terminal and saved to wordcount_results.csv.
Files

wordcount.py — the main script
wc_helpers.py — helper functions used by the main script
wordcount_results.csv — created automatically when you run the program

How to run it
python wordcount.py
The program will ask you for the word, the file or folder, and whether the search should be case-sensitive.
You can also skip the questions by passing arguments directly:
python wordcount.py <word> <file_or_folder> <y_or_n>
Example: python wordcount.py spam my_folder n
Features

Search a single file or an entire folder
Case-sensitive or case-insensitive (your choice)
Won't crash if you mistype a path — just asks again
Search as many times as you want without restarting
Saves all results to wordcount_results.csv
Only single words or two-word phrases allowed — longer phrases give an error

Known issues

Does not search inside sub-folders
The CSV file keeps growing — delete it manually to start fresh
