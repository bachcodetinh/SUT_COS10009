# Rainfall Statistics
# Design a program that lets the user enter the total rainfall for each of 12 months into a list. 

# The program should calculate and display the total rainfall for the year, 
# the average monthly rainfall, the months with the highest and lowest amount.

def get_rainfall() -> list[float]:
    year_rainfall = []
    for i in range(12):
        year_rainfall.append(float(input(f"Please enther the total rainfall for month {i+1}: ")))

    return year_rainfall

def total_rainfall(y_r: list[float]) -> float:
    total = 0
    for m in y_r:
        total += m
    return total

def average_rainfall(y_r: list[float]) -> float:
    total = 0
    for m in y_r:
            total += m
    average = total / 12
    return average

def high_low_rainfall(y_r: list[float]) -> str:
    lowest = min(y_r)
    highest = max(y_r)
    return f"{y_r.index(lowest)+1} and {y_r.index(highest)+1}"

def main():
    year_rainfall = get_rainfall()
    print(f"Total rainfall for this year is {total_rainfall(year_rainfall)}")
    print(f"Average rainfall for this year is {average_rainfall(year_rainfall)}")
    print(f"The lowest and highest rainfall months are {high_low_rainfall(year_rainfall)}")

if __name__ == '__main__':
    main()