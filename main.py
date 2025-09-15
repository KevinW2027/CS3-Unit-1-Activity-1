# define your functions here 
# Part A: Functions with No Arguments + No Return
def make_sandwich():
    print("Take out 2 pieces of bread")
    print("Take out a piece of tomato and cheese")
    print("Put the tomato and cheese between the bread")

def how_to_fight_a_dragon():
    print("Step1: Unsheath your sword")
    print("Step2: WHAT ARE YOU THINKING? RUNNNNNNN!")
# PART B: Functions with Arguments + No Return
def nba_final_matchup(east_winners, west_winners):
    print(f"From the East: {east_winners}")
    print(f"From the West: {west_winners}")

# PART C: Functions with Arguments + Return
def video_game_match(hero_one, hero_two):
    return f"{hero_one}v.s. {hero_two}!"
# PART D: Functions with Optional Arguments
def add_powerup(hero, powerup="speed++"):
    print(f"Giving the {powerup} powerup to {hero}")


# PART E: Review Challenge
def main():
    print("hello world")
    east_win = input("East winner ")
    west_win = input("West winner ")
    hero1 = input("hero1 ")
    hero2 = input("hero2 ")
    herop = input("Powerup hero ")
    make_sandwich()
    how_to_fight_a_dragon()
    nba_final_matchup(east_win, west_win)
    video_game_match(hero1, hero2)
    add_powerup(herop)
# call your functions in the main

if __name__ == "__main__":
    main()
