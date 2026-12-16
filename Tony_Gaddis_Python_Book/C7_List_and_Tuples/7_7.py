# Driver's License Exam

# The local driver’s license office has asked you to create an application 
# that grades the written portion of the driver’s license exam. 

# The exam has 20 multiple-choice questions.
# Your program should store these correct answers in a list. 

# The program should read the student’s answers for each of the 20 questions 
# from a text file and store the answers in another list. 
# After the student’s answers have been read from the file, 
# the program should display a message indicating whether the student passed or failed the exam. 

# (A student must correctly answer 15 of the 20 questions to pass the exam.) 

# It should then display the total number of correctly answered questions, 
# the total number of incorrectly answered questions, 
# and a list showing the question numbers of the incorrectly answered questions.

def read_file(FileName: str) -> list[str]:
    ans_list = []
    with open(f"{FileName}.txt") as file:
        for line in file:
            ans_list.append(line.strip('\n'))
    return ans_list

def compare_answer(key: list[str], test: list[str]) -> list:
    mark = 0
    wrong_question_numbers = []
    result = []
    for i in range(len(key)):
        if key[i] == test[i]:
            mark += 1
        else:
            wrong_question_numbers.append(i+1)
    result.append(mark)
    result.append(wrong_question_numbers)
    return result

def check_pass(result: list) -> None:
    mark = result[0]
    wrong_question_numbers = result[1]

    if (mark >= 15) and (mark < 20):
        print("You have passed the exam!")
        print(f"Your mark is {mark}.")
        print(f"You have {len(wrong_question_numbers)} incorrect answers")
        print(f"They are {wrong_question_numbers} \n")
    elif mark == 20:
        print("You have passed the exam with all correct answers!")
        print(f"Your mark is {mark}. \n")
    else:
        print("You failed the exam!")
        print(f"Your mark is {mark}.")
        print(f"You have {len(wrong_question_numbers)} incorrect answers")
        print(f"They are {wrong_question_numbers} \n")

def main():
    key = read_file("answer_key")
    test_fail = read_file("answer_test_fail")
    test_pass = read_file("answer_test_pass")

    mark_fail = compare_answer(key, test_fail)
    mark_pass = compare_answer(key, test_pass)
    mark_full = compare_answer(key, key)

    check_pass(mark_fail)
    check_pass(mark_pass)
    check_pass(mark_full)

if __name__ == '__main__':
    main()