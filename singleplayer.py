import random
# check the devlogs as to this one :D
from connect4 import mainloop as connect_loop
from battleship import mainloop as battleship_loop

while True:
    try:
        print("WELCOME TO GAMEHUB")
        choice = int(input("As of now, there are 2 games working. Would you like to play (1) Connect 4, or (2) Battleship?").strip())
        if choice == 1:
            connect_loop()
        else:
            battleship_loop()
    except ValueError:
        print("Enter 1, or 2")


# the method im gonna be doing is having this file be the main directory for all the games, with error handling, so that main can stay nice and clean
