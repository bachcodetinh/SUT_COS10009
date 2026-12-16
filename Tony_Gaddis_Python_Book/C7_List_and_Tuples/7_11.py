LoShu = ((4,9,2),(3,5,7),(8,1,6))
NotLoShu = ((1,2,3),(1,2,3),(1,2,3))

def test_loshu (lst: list) -> str:
    check_row = 0
    check_col = 0
    sum_dia = 0
    sum_sub_dia = 0
    numbers = []
    for r in range(3):
        for c in range(3):
            numbers.append(lst[r][c])
    if sorted(numbers) != [1,2,3,4,5,6,7,8,9]:
        return "This is not a valid Lo Shu 2D list."

    for r in range(3):
        sum_row = 0
        for c in range(3):
            sum_row += lst[r][c]
        if sum_row == 15:
            check_row += 1
    for c in range(3):
        sum_col = 0
        for r in range(3):
            sum_col += lst[r][c]
        if sum_col == 15:
            check_col += 1
    for d in range(3):
        sum_dia += lst[d][d]
    for d in range(3):
        sum_sub_dia += lst[d][2 - d]
    if (check_row == 3) and (check_col == 3) and (sum_dia == 15) and (sum_sub_dia == 15):
        return "This is a Lo Shu Magic Square"
    else:
        return "This is not a Lo Shu Magic Square"

def main():
    print(test_loshu(LoShu))
    print(test_loshu(NotLoShu)) 

if __name__ == '__main__':
    main()