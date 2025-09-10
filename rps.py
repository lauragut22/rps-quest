import random

rps_moves = ["rock", "paper", "scissors"]

rps_dic={
    "r" : "rock",
    "s" : "scissors",
    "p" : "paper"
}


def ask_input():
    move = input("what's your move? ")
    if move.lower() in rps_moves:
        return move.lower()
    elif move.lower() in rps_dic.keys():
        return rps_dic[move.lower()]
    else:
        print("this is not a valid move!")
        exit()


def random_pick():
    move = random.choice(rps_moves)
    return move


def decide_winner(user: str, cpu: str) -> str:
    results={
    ("rock", "rock"): "draw",
    ("paper", "paper") : "draw",
    ("scissors", "scissors") : "draw",
    ("rock", "paper") : "lose",
    ("rock", "scissors") : "win",
    ("paper", "rock") : "win",
    ("paper", "scissors") : "lose",
    ("scissors", "rock") : "lose",
    ("scissors", "paper") : "win"
    }
    result=results[(user, cpu)]   #on behalf of the user
    return result


def rps_game():
    user=ask_input()
    cpu=random_pick()
    result=decide_winner(user, cpu)
    if result == "draw":
        print(f"you chose {user}, the computer picked {cpu}, hence its a {result}")
    else:
        print(f"you chose {user}, the computer picked {cpu}, hence you {result}")

rps_game()