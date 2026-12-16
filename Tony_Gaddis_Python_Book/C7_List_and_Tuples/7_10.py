def read_file(FileName: str) -> list[str]:
    win_list = []
    with open(f"{FileName}.txt") as file:
        for line in file:
            win_list.append(line.strip('\n'))
    return win_list

def main():
    win_list = read_file("WorldSeriesWinners")
    team = input("Please enter a team name: ")
    print(f"Team {team} won {win_list.count(team)} times from 1903 to 2009.")

if __name__ == '__main__':
    main()