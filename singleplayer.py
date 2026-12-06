import random
# sigh oh sigh, i just realised that this is meant to be MULTIPLAYER games... not anymore, lol.
# anyway, i have a fun rant that the pour soul reviewing this will get to see
# im the c3 lead for this cubesat project at my school; im doing more of the software side (to no susprise obv)
# but theres this guy (also important to note that im the only girl on the cs team, out of 5 of us)
# and hes meant to be my underling (bad word but ykwim), but then on the proposal, he put HIMSELF as the lead???
# so thats how I learned that hes been talking carp about me to the other guys on cs, one of which is asking our mutual cs teacher for a letter of rec (hes a senior)
# the senior made me cry in class last semester, and this year the teacher isnt writing a letter of rec for him (ghosted him lol)
# and the cubesat faker guy? well, im ditching the c3 team. he says i dont do anything when in reality, he bulldozes over me whenever i freaking try to do ANYTHING. 
# anyway, hope he has fun managing that dumpsterfire, while i get to have fun on science team <3
# this is a very long comment lol, but it only took 4 mins to write bc im so motivated to share the tea with some mysterious person who may not even read it
# but yeah, i kinda just hate how women in stem are always treated like this, plus ofc im a poc, but yk, it is what it is........................ (but vengeance and fate will come for all the guys on the cs team. IT WILL)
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
