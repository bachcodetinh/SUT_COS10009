from time import perf_counter
FIB_N = [5, 10, 15, 20, 25, 30, 35]
ARRAY_N = [100, 1000, 10000, 100000, 1000000, 10000000]
SAMPLE = 1

# ----------------------------
# -------- Read Input --------
# ----------------------------
def read_input(filename: str) -> tuple[int, list[int]]:
    with open(filename, "r") as f:
        scale = int(f.readline())
        arr = [0] * scale  
        for i in range(scale):
            arr[i] = int(f.readline())
        return scale, arr

# -------------------------------
# -------- Linear Search --------
# -------------------------------
def linear_search(arr: list[int], scale: int, x: int) -> int:
    for i in range(scale):
        if arr[i] == x:
            return i
    return -1

# ----------------------------
# -------- Merge Sort --------
# ----------------------------
def merge(arr: list[int], temp: list[int], l: int, m: int, r: int) -> None:
    i = l
    j = m + 1
    k = l

    while i <= m and j <= r:
        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i += 1
        else:
            temp[k] = arr[j]
            j += 1
        k += 1

    while i <= m:
        temp[k] = arr[i]
        i += 1
        k += 1

    while j <= r:
        temp[k] = arr[j]
        j += 1
        k += 1

    for idx in range(l, r + 1):
        arr[idx] = temp[idx]

def merge_sort(arr: list[int], temp: list[int], l: int, r: int) -> None:
    if l >= r:
        return

    m = l + (r - l) // 2
    merge_sort(arr, temp, l, m)
    merge_sort(arr, temp, m + 1, r)
    merge(arr, temp, l, m, r)


def sort_array(arr: list[int], scale: int) -> None:
    if scale <= 1:
        return
    temp = [0] * scale
    merge_sort(arr, temp, 0, scale - 1)


def print_first_10(arr: list[int], scale: int) -> None:
    limit = min(10, scale)
    for i in range(limit):
        print(arr[i], end=" ")
    print()

# -------------------------------------
# -------- Fibonacci Recursion --------
# -------------------------------------
def fibonacci(lim: int) -> str:
    if lim <= 1:
        return lim
    return fibonacci(lim - 1) + fibonacci(lim - 2)

# --------------------------------
# -------- Time Measuring --------
# --------------------------------
def main() -> None:
    scale, arr = read_input(f"input_{n}.txt")
    for n in ARRAY_N:
        for i in range(SAMPLE):
            # Measure Linear Search
            start_lise = perf_counter()
            result_lise = linear_search(arr, scale, -1)
            end_lise = perf_counter()
            print(f"Round {i} - Result for Linear Search is {result_lise}, time is {end_lise - start_lise:.6f}s")

    for n in ARRAY_N:
        for i in range(SAMPLE):
            arr_copy = arr.copy()      

            # Measure Merge Sort
            start_meso = perf_counter()
            sort_array(arr_copy, scale)
            end_meso = perf_counter()
            print(f"Round {i} - Time for Merge Sort is {end_meso - start_meso:.6f}s")

    #Measure Fibonacci Recursion
    for n in FIB_N:
        for i in range(SAMPLE):
            start_fib = perf_counter()
            fibonacci(n)
            end_fib = perf_counter()
            print(f"Time for Fibonacci Recursion at N = {n} is {end_fib - start_fib:.6f}s")
    

if __name__ == "__main__":
    main()