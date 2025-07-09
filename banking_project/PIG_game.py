import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)

    return roll
while True:
    p = input("Enter the Number of players playing(2-4): ")
    if p.isdigit():
        p = int(p)
        if 2 <= p <=4:
            break
        else:
            print("Must be between 2 - 4 players")
    else:
        print("Invalid, try again")

print()

max_score = 50
player_scores = [0 for _ in range(p)]

while max(player_scores) < max_score:
    for player_id in range(p):
        print("\nPlayer", player_id + 1, "turn has just started!\n")
        current_score = 0
        while True:
            should_roll = input("Would you like to roll (y): ")
            if should_roll.lower() != 'y':
                break    

            value = roll()
            if value == 1:
                print("You rolled a 1! Turn done!")
                current_score = 0
                break
            else:
                current_score += value
                print("You rolled a:", value)

            print("you score is: ", current_score)
        
        player_scores[player_id] += current_score
        print("Your total score is: ",player_scores[player_id])