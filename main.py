import random
wellcome_massage = "Wellcome To Treasure Island"
treasure_position = random.randint(1, 4 )

print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-")
print(f"-_- {wellcome_massage} -_-")
print("-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-")

username = input("username: ")

while username == "":
    username = input('Please input username: ')
print(f"Hello {username} Wellcome To Trasure Island")

cave = "|_|"
empty_cave = [cave] * 4

cave = empty_cave.copy()
cave[treasure_position - 1] = "|💰|"
empty_cave = ' '.join(empty_cave)
cave = ' '.join(cave)


print(f'''
{username} Try To Pay Attention To The Cave
    
    
    {empty_cave}
''')

while True:
    try:
        user_choice = int(input("where is the Treasure? [1/2/3/4] "))
        confirm = input(f"{username} choice position {user_choice}. Are you sure? (yes/no): ").lower()
        if confirm == "yes":
            break
        elif confirm == "no":
            print("Alright, let's choice again ")
        else:
            print("Invalid input, Please type 'yes' or 'no' ")
    except ValueError:
        print("please enter a valid number between 1, 2, 3, or 4")

print(f"{username} Option are {user_choice}")

if user_choice == treasure_position:
    print(f"{cave}, \ncongratulations {username} won")
else:
    print(f"{cave}, \n {username} choice is wrong the treasure is at {treasure_position} ")