import random
random.seed(10)
start_input = 100
max_input = 10000000
step = 10

while start_input <= max_input:
    with open(f"input_{start_input}.txt", "w") as i:
        i.write(f"{start_input}\n")
        a = list(range(1,start_input + 1))
        random.shuffle(a)
        for num in a:
            i.write(f"{num}\n")
    start_input *= step