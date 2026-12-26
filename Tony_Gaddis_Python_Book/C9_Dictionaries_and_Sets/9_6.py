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

def main():
    file_1 = read_file("second_sample_words_file.txt")
    file_2 = read_file("third_sample_words_file.txt")
    print(file_1)
    print(file_2)

if __name__ == "__main__":
    main()