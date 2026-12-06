from time import perf_counter

def linear_search(arr, scale, x):
    for i in range(scale):
        if arr[i] == x:
            return i
    return -1

def read_input(file):
    with open(f"{file}", "r") as f:
        arr = []
        scale = int(f.readline())
        i = 0
        while i < scale:
            arr.append(int(f.readline()))
            i += 1
        return scale, arr

def main():
    file = input("Enter input's file name: ")
    scale, arr = read_input(file)
    start = perf_counter()
    result = linear_search(arr, scale, -1)
    end = perf_counter()
    print(f"Result is {result}, time is {end - start}")

main()