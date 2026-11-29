import random
# for random column drops

def print_grid(grid):
    for row in grid:
        print(*row)
        # the star unpacks it (asterik but ykwim)

def computer_move(grid, player_token, robotoken, selected_strat=None):
    # logically this should account for player moves, add this after everything else works tho
    # ok im usin my brain now guys, we are SO making the BEST algo (top ten lies)
    # three main strats: offensive (push winning over defense), defensive (focus more on blocking connects), and something else (idk)
    
    strats = ["off", "def", "bal"] # balanced ig, maybe just randomranint for that one
    if selected_strat == None:
        selected_strat = random.choice(strats) # i hate my var naming sometimes bro, wtf is strats, selecetd trats, slime me out
        # sorry guys my life has just been really shitty for these past few days
        # i wont go into the details of it but it has made me write a ton of nonsensical code
        # now my keyboard is all wet and snotty lol
    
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
        computer_move(grid, player_token, robotoken, selected_strat="off") # for  som reason i wrote offensive lmao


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

def something_important_later():
    pass

def mainloop():
    grid = []
    for x in range(6):
        grid.append(["|   |", "|   |", "|   |", "|   |", "|   |", "|   |" ])
    print_grid(grid)

    # for for loop, also going to have an internal strategy method for the robot
    ongoing = True
    player_win = None
    ai_strat = None # ik its not an ai but im not typing it as "algo strat"
    ai_token = "⊛" # doomscrolled wikipedia for something VERY niche

    # need to lock in so bad rn
    # happy birthday to 500 bugs or som

    while ongoing == True:
        print("were doing connect 4")
        token = input("One character for token ")
        while True:
            print_grid(grid)
            player_inp = int(input("What column would you like to place your token in ")) - 1
            player_move(player_inp, token, grid)
            if check_win(grid) == token:
                print("YO WON") # NOTE NOTE NOTE 
                # NOTE NOTE NOTE YOU MUST MAKE WIN FUNC ACTUALLY CHECK WHO WINS, NOT JUST A WIN IN GENERAL
            computer_move(grid, token, ai_token, selected_strat="def")
            if check_win(grid) == "| " + ai_token + " |":
                print("you louse")

# NOTE NOTE NOTE
# ADD EXCEPTION IF USE CHOOSES SAME TOKEN!!!!!!!   !!!!!!! NOTE NOTE NOTE NOTE
# im typing note bc it goes a differnet colour for some reason lol

# just found a fun new button, on chromebooks, you can make websites into apps????/ very weird but cool
mainloop()