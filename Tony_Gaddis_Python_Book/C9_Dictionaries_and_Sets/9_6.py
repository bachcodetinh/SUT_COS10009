# 6. File Analysis

# Write a program that reads the contents of two text files and compares them in the following ways:

# ⚬ It should display a list of all the unique words contained in both files.
# ⚬ It should display a list of the words that appear in both files.
# ⚬ It should display a list of the words that appear in the first file but not the second.
# ⚬ It should display a list of the words that appear in the second file but not the first.
# ⚬ It should display a list of the words that appear in either the first or second file, but not both.

# Hint: Use set operations to perform these analyses.

def read_file(name :str) -> list:
    with open(name, "r") as file:
        raw = file.readlines()
        for i in range(len(raw)):
            raw[i] = raw[i].rstrip('\n')
    return raw

def print_set(Set :set) -> None:
    for item in Set:
        print(item, end = ',')
    print()
    print()

def main():
    file_1 = read_file("second_sample_words_file.txt")
    file_2 = read_file("third_sample_words_file.txt")
    set_1 = set(file_1)
    set_2 = set(file_2)
    union = set_1 | set_2
    difference = set_1 - set_2
    intersection = set_1 & set_2
    sym_diff = set_1 ^ set_2

    print("All the unique words contained in both files: ")
    print_set(union)

    print("Words that appear in both files: ")
    print_set(intersection)

    print("Words that appear in the first file but not the second: ")
    print_set(set_1 - intersection)

    print("Words that appear in the second file but not the first: ")
    print_set(set_2 - intersection)

    print("Words that appear in either the first or second file, but not both: ")
    print_set(sym_diff)
if __name__ == "__main__":
    main()