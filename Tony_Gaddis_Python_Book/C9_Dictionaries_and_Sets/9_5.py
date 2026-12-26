# 5. Word Frequency

# Write a program that reads the contents of a text file. 

# The program should create a dictionary in which the keys 
# are the individual words found in the file and the values 
# are the number of times each word appears. 

# For example, if the word “the” appears 128 times, 
# the dictionary would contain an element with 'the' as the key 
# and 128 as the value. 

# The program should either display the frequency of each word 
# or create a second file containing a list of each word and its frequency.
def read_file(name :str) -> list:
    with open(name, "r") as file:
        raw = file.readlines()
        for i in range(len(raw)):
            raw[i] = raw[i].rstrip('\n')
    return raw

def process_list(raw :list) -> dict:
    clean = {}
    for i in raw:
        freq = raw.count(i)
        if i not in clean:
            clean[i] = freq
    return clean

def main():
    words = read_file("sample_words_file.txt")
    word_frequency = process_list(words)
    print(word_frequency)


if __name__ == "__main__":
    main()