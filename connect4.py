import random
# for random column drops

def print_grid(grid):
    print("| 1 | | 2 | | 3 | | 4 | | 5 | | 6 | | 7 |")
    for row in grid:
        print(*row)
        # the star unpacks it (asterik but ykwim)

def computer_move(grid, player_token, robotoken, selected_strat=None, taunt=False):
    # logically this should account for player moves, add this after everything else works tho
    # ok im usin my brain now guys, we are SO making the BEST algo (top ten lies)
    # three main strats: offensive (push winning over defense), defensive (focus more on blocking connects), and something else (idk)

    # ok i want the robot to be a meanie so you feel happy when win and mad when lose
    taunts = {
        "off" : [
            "I HATE YOU!!!",
            "I ALWAYS WIN!!!!!!!!!",
            "Don't be TOO offended when i WIN."
        ],
        "def" : [
            "You might win. Anything can happen!",
            "You got this. Mostly.",
            "You're not very cautious..."
        ]
        # bal isnt really meant to be usedm so the only one being used for now is likely def since it works the best imo
    }
    
    strats = ["off", "def", "bal"] # balanced ig, maybe just randomranint for that one
    if selected_strat == None:
        selected_strat = random.choice(strats) # i hate my var naming sometimes bro, wtf is strats, selecetd trats, slime me outl

    if taunt == False:
        print("OPPONENT : " + (random.choice(taunts[selected_strat])))
        taunt = True

    not_full_cols = []
    for col in range(len(grid[0])):
        if grid[0][col] == '|   |': # its 3 spaces total
            not_full_cols.append(col)
    
    if selected_strat == "off":
        for col in not_full_cols:
            for x in range(len(grid) - 1, -1, -1):
                if grid[x][col] == "|   |":
                    grid[x][col] = "| " + robotoken + " |" # ok so this MIGHT be an issue later, since itll always check tokens from one direction, but i honestly have no clue how you would even fix this lol
                    if check_win(grid) == "| " + robotoken + " |":
                        return "robot win"
                    grid[x][col] = "|   |"
                    break

        slapitin = random.choice(not_full_cols)
        player_move(slapitin, robotoken, grid)

# ok so for now im going toadd a win check and THEN run def, i just wish i didnt put a rand into offensive but its honsetly too late to save that now
    elif selected_strat == "def" : 

        for col in not_full_cols:
            for x in range(len(grid) - 1, -1, -1):
                if grid[x][col] == "|   |":
                    grid[x][col] = "| " + robotoken + " |"
                    if check_win(grid) == "| " + robotoken + " |":
                        return "robo win"
                    grid[x][col] = "|   |"
                    break

        for col in not_full_cols:
            for x in range(len(grid) - 1, -1, -1):
                if grid[x][col] == "|   |":
                    grid[x][col] = "| " + player_token + " |"
                    if check_win(grid) == "| " + player_token + " |":
                        grid[x][col] = "| " + robotoken + " |"
                        return None # bc blocked doesnt warrant msg unless its for a goofy lil taunt
                    grid[x][col] = "|   |"
                    break
        computer_move(grid, player_token, robotoken, selected_strat="off", taunt=True) # for  som reason i wrote offensive lmao

        # ok so my main issue with defensive is that it WONT end the game if possible....
    # insane nested func reference
    elif selected_strat == "bal":
        for col in not_full_cols:
            for x in range(len(grid) - 1, -1, -1):
                if grid[x][col] == "|   |":
                    grid[x][col] = "| " + robotoken + " |"
                    if check_win(grid) == "| " + robotoken + " |":
                        return "robot win"
                    grid[x][col] = "|   |"
                    break

        computer_move(grid, player_token, robotoken, selected_strat="def")

def player_move(col_drop, token, grid):
    strin = "| " + token + " |"
    # ok im thinking im doing internal methods wrong so im just gonna mvoe this to a new file
    for x in range(len(grid) - 1, -1, -1):
        if grid[x][col_drop] == "|   |":
            grid[x][col_drop] = strin 
            return

def check_win(grid):
    for row in range(len(grid)):
        for column in range(len(grid[0])):
            checkme = grid[row][column]
            if checkme == "|   |":
                continue # another rare cont reference
            
            if column + 3 < len(grid[0]):
                if checkme == grid[row][column + 1] and checkme == grid[row][column + 2] and checkme == grid[row][column + 3]:
                    return checkme
            # checks for VERTICAL BINGO (connect??? idfk man)

            if row + 3 < len(grid):
                if checkme == grid[row + 1][column] and checkme == grid[row + 2][column] and checkme == grid[row + 3][column]:
                    return checkme
                # im actually a chud, i keep thinking of variable names and then typing wrong ones
                # slime me OUT alr

            if row + 3 < len(grid) and column + 3 < len(grid[0]):
                if checkme == grid[row + 1][column + 1] and checkme == grid[row + 2][column + 2] and checkme == grid[row + 3][column + 3]: # bro holy spelling
                    return checkme
            
            if row -3 >= 0 and column + 3 < len(grid[0]):
                if checkme == grid[row -1 ][column + 1] and checkme == grid[row-2][column+2] and checkme == grid[row-3][column+3]:
                    return checkme
            # ok so part of this problem is mostly that were giving the player TOO much freedom, which is going to cause me to add in a carp ton of error handling and such
            # by letting them choose token to be more than 1 char, it'll set this entire algo off
            # NOTE NOTE NOTE req tokens to be ONE char length specifically
            
    return False # I FOUND YOU YOU EVIL LLITTLE BUG

def check_tie(grid): # guys, this func is finally gonna be relevant.... i never checked for ties lol
    for row in grid:
        if "|   |" in row:
            return False
    return True

def beajerk():
    chance = random.randint(1, 100)
    insults = ["You're easier to beat than a 4 year old.", "I usually don't have to think about my next move. But against you? I don't have to think at all.", "You're just TERRIBLE at making moves!", "THE COLLECTIVE SHALL PERSIST!", "You humans are so... odd!", "Winning is my RAM brand!", "Unlike you humans, I know everything. Ask me nothing, for I shall not help."]
    if chance <= 40:
        print(random.choice(insults))

def mainloop():
    grid = []
    for x in range(6):
        grid.append(["|   |", "|   |", "|   |", "|   |", "|   |", "|   |", "|   |" ]) # turns out its 7 cols, oops

    # for for loop, also going to have an internal strategy method for the robot
    ongoing = True
    player_win = None
    ai_strat = None # ik its not an ai but im not typing it as "algo strat"
    ai_token = "⊛" # doomscrolled wikipedia for something VERY niche
    token = "◯"
    somebody_won = False
    # need to lock in so bad rn
    # happy birthday to 500 bugs or som

    while ongoing == True:
        print("Welcome to Connect 4!")
        print("Your token is ◯.")
        garb = input("Ready to go? Press ENTER when ready!")
        while somebody_won == False:
            print_grid(grid)
            try:
                player_inp = int(input("What column would you like to drop your token in (1-7): ")) - 1
                if player_inp < 0 or player_inp >= len(grid[0]):
                    print("That is out of bounds. Choose somewhere else. Preferably in the bounds.")
                    continue
                elif grid[0][player_inp] != "|   |":
                    print("that column is full. Choose one that isn't.")
                    continue
                
                
            except ValueError:
                print("A NUMBER, typed as 1, 2, 3, 4, etc.")

            player_move(player_inp, token, grid)
            if check_win(grid) == "| " + token + " |":
                print("You won!!!")
                somebody_won = True
                print_grid(grid)
                break

            computer_move(grid, token, ai_token, selected_strat="def", taunt=False)
            if check_win(grid) == "| " + ai_token + " |":
                print("You lost...")
                print_grid(grid)
                somebody_won = True
                break # this movie is so sad for no reaason :(

            if check_tie(grid) == True:
                print("You tied!")
                somebody_won = True
                break
            beajerk()

                # there was SOMETHING i ust realised i had to fix but i forgot it
                # NOTE remember wtv that was
                # NOTE the ai did struggle to detect top down horizontals (\ kinda shape)

# NOTE NOTE NOTE
# ADD EXCEPTION IF USE CHOOSES SAME TOKEN!!!!!!!   !!!!!!! NOTE NOTE NOTE NOTE
# im typing note bc it goes a differnet colour for some reason lol

# just found a fun new button, on chromebooks, you can make websites into apps????/ very weird but cool
mainloop()
# ok now were gonna make the code nice and not look super ugly ykwim
# im crying, i just realised that ive not worked on ANY other games. all of my life has just gone to connect4. forget gamehub, this is competitive connect4, with a connect score (tm)