import random

# so i dont fully remember how battleship works, so a decent part of this is gonna be trial and error
# main things are: x*x grid, 6-8 (??) ships, ships cannot be touching eachother (might ignore that rule)
# NOTE ctrl space makes random stuff show up????????? gottta love learning stuff everyday
# ship lengths of 5, 4, 3, 3, 2

def make_board():
    board = []
    for row in range(10):
        board.append([" - "] * 10) # ok it was working how i thought it would bc my dumbah made the box just append one time lmao
    return board 

def print_board(board):
    print("   1   2   3   4   5   6   7   8   9  10")
    letters = "ABCDEFGHIJ"
    letternum = 0
    for row in board:
        print(letters[letternum], *row)
        letternum += 1
        # sadly i  couldnt figure out how to line it up, so this is gonna work for now. id rather have something that looks mostly ok, rather than something that is 99 percent close to being perfect but i cant fix the last 1 percent

def place_ship(board, row, col, length, vert_or_horiz): # so i learned you CAN put the ships next to eachother, gamepigeon was just lying ig
    # this is already looking harder than i thought it would be
    if vert_or_horiz == "H":
        if col + length > 10: # hardcode ten in
            return False
        # i think this works as i think it should???
        for i in range(length):
            if board[row][col + i] == " S ": # im gonna have to find some way to show a boat/ship
                return False
        for i in range(length):
            board[row][col + i] = " S " # no clue how else to do it, but first for loop checks if theres anymore boats neearby
        return board

    elif vert_or_horiz == "V":
        if row + length > 10:
            return False
        for i in range(length):
            if board[row + i][col] == " S ":
                return False
        for i in range(length):
            board[row + i][col] = " S " # im crine why am i ap chud
    return board
# ok given this mostly works, we now have to make the computer be able to slap in ships, which honestly sounds like a big pain

def computer_ships(board):
    ship_lengths = [5, 4, 3, 3, 2]
    for length in ship_lengths:
        placed_ship = False
        while placed_ship == False:
            row = random.randint(0, 9)
            col = random.randint(0, 9)
            direction = random.randint(1, 2)
            if direction == 1:
                direction = "H"
            else:
                direction = "V"
            sucess = place_ship(board, row, col, length, direction)
            if sucess != False:
                placed_ship = True
    return board

def ai_ships(targets, player_board):
    # i lowk love writing the algos for these, even tho theyll prolly be super irrelevant to anything else
    if len(targets) == 0:
        while True:
            row = random.randint(0, 9)
            col = random.randint(0, 9)
            if player_board[row][col] in [" S ", " - "]:
                break
    else:
        while len(targets) > 0:
            target_coords = targets.pop()
            row = target_coords[0]
            col = target_coords[1] # omg i just realised that it would be so cute to have little pixel art things in readme NOTE NOTE do THIS
            if player_board[row][col] in [" - ", " S "]:
                break
        # im very unsure about this function working at all how i think it will
        # we ball though
        else:
            while True:
                row = random.randint(0,9)
                col = random.randint(0,9)
                if player_board[row][col] in [" - ", " S "]: # i literally should have just made a var with - and s in it, im so tired of typing this one phrase 500 times
                    break
    letters = "ABCDEFGHIJ"
    row_letter = letters[row] # yo whys it so much eaier to just do this instead of translating letter to num

    if player_board[row][col] == " S ":
        print(f"The ENEMY fleet fires at {row_letter}{col + 1}... and HITS a ship!")
        player_board[row][col] = " X "
        if row - 1 >= 0 and player_board[row - 1][col] in [" - ", " S "]: # yeah get ready for the four MOST repetitive if statements youve ever seen..............
            targets.append([row - 1, col])
        if row + 1 <= 9 and player_board[row + 1][col] in [" S ", " - "]:
            targets.append([row + 1, col])
        if col - 1 >= 0 and player_board[row][col - 1] in [" S ", " - "]:
            targets.append([row, col - 1])
        if col + 1 <= 9 and player_board[row][col + 1] in [" S ", " - "]: # well, that explains why it wasnt working, i really gotta test my code more before running it and having a crisis over where the bug is
            targets.append([row, col + 1])
        # this is genuinely such bad code lmao

        return True
    else:
        print(f"The ENEMY fleet fires at {row_letter}{col + 1}... and MISSES!")
        player_board[row][col] = " O "
        return False
# i was gonna make a checkwin func but i just realised id have to pass a ton of things to the func so i think mainloop is just  gonna become a massive func

def mainloop():
    ships = [5, 4, 3, 3, 2]
    ai_targets = [] # im defining it here bc i remember something vaugely about it being better to define lists that transcend the function out of it (this is such a bad explaination but ykwim???????)
    letters = "ABCDEFGHIJ" # i literally just realised i couldve just done a for loop by adding letters and going through them, literally a like 5 line solution to the if/elif hell, its kinda too late but i might work on it/revamp that part of the code later
    hits = 0
    enemy_hits = 0
    total_hits = 17 # basically if 17 hits can be counted, the player mustve hit all ships
    player_board = make_board()
    computer_board = computer_ships(make_board())
    for ship in ships:
        while True:
            try:
                print_board(player_board)
                coords = input(f"Where would you like to put your ship (length of {ship})? (A1, B2, etc) ").strip().upper()
                # i literally just realised that 10 is on the grid...... meaning i have to use list splicing
                # when i learned that 4 years ago, i hated it, but perhaps ill like it now?
                letter = coords[0].upper()
                number = int(coords[1:]) #  one to end
                # ok so after doing that it wasnt too bad so idfk why i was such a chud about it
                # now the issue is i have NO idea how to make the number be  correlated to a letter
                # so............... prepare for the WORST toby fox ah code ever
                if letter == "A":
                    row = 0
                elif letter == "B": 
                    row = 1
                elif letter == "C":
                    row = 2
                elif letter == "D":
                    row = 3 # omg i feel like such a chud rn
                elif letter == "E": 
                    row = 4
                elif letter == "F":
                    row = 5
                elif letter == "G": # i have to go to J
                    row = 6
                elif letter == "H":
                    row = 7
                elif letter == "I":
                    row = 8
                elif letter == "J":
                    row = 9
                else:
                    raise ValueError

                direction = input("What direction would you like to place your ship in? (V/H) ").strip().upper()
                if direction not in ["V", "H"]:
                    raise ValueError

                sucess = place_ship(player_board, row, number - 1, ship, direction)
                if sucess:
                    print_board(player_board)
                    print("\n- - - - - - - - - - - - - - - - - -\n") # adding this bc it hurt my eyes to have to see the board be printed again without seperation
                    break
                else: 
                    print("That interferes with one of your already placed ships! Choose a different spot! Make sure the location even exists!!!")
 # github keeps randomly forcing me to refresh which is so freakn annoying
 # it turns out this is NOT githubs fault, its my wifi, im sorry github
            except ValueError, IndexError:
                print("Please follow the instructions!")
                print("Your ship placement may not be fully on the board, or you entered a bad input! Note that when placing ships, we use a top-down, left-right method!")

    # THIS indentation level is meant to be for the core attack loop
    player_ping_board = make_board()
    print("From the depths, a fleet of ghostly ships approaches..!")
    while True:
        print("Discovered Enemy Fleet:")
        print_board(player_ping_board)
        # i wish i knew a way to split the terminal into two so i could show two boards, ik theres a way but its not gonna be the way i want it
        try: # player turn has inputs so try in case we need to catch dirty inputs
            print("X = HIT | O = MISS | - = UNKNOWN")
            guess = input(f"Where would you like to fire at? (A1-J10) ").strip().upper()
            row = guess[0]
            col = int(guess[1:]) - 1 # NO NO NO I SENSE GITHUB WIFI EXPLODING IN TWO SECONDS NO PLEASE NO NO NOOOOOOOOOOOOO
            if row == "A": # yep, its this again (lmao)
                row = 0
            elif row == "B":
                row = 1
            elif row == "C":
                row = 2
            elif row == "D":
                row = 3
            elif row == "E":
                row = 4
            elif row == "F":
                row = 5
            elif row == "G":
                row = 6
            elif row == "H":
                row = 7
            elif row == "I":
                row = 8
            elif row == "J":
                row = 9 # the BEST code of all time (lies)
            else:
                raise ValueError

            if col < 0 or col > 9:
                raise ValueError

            if  player_ping_board[row][col] != " - ":
                print("You've already fired there! Choose a different spot. ")
                continue # yeah i really hate to say it but continue is REALLY slowly becoming more and more common
            
        except ValueError, IndexError:
            print("Please enter in the correct format (A1, F5, etc)")
            continue # SECOND continue in barely 10 lines, nooo

        if computer_board[row][col] == " S ":
            print("...")
            print("HIT!!!!")
            computer_board[row][col] = " X "
            player_ping_board[row][col] = " X "
            hits += 1
        else:
            print("...")
            print("...Miss.")
            player_ping_board[row][col] = " O "
    
        if hits == total_hits:
            print("You sank all of the ENEMY ships!") # idk why but i like when the enemy is cap, kinda brings importance to it
            break

        if ai_ships(ai_targets, player_board): # since it returns true, we just use it to count if the ai hit 17
            enemy_hits += 1

        print("YOUR FLEET")
        print_board(player_board)

        if enemy_hits == total_hits:
            print("The ENEMY sank all of your ships...")
            break
        print("- - - - - - - - - - - - - - - - - - - - -")

# idk what igg will be so bye bye func

mainloop()