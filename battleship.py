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

def mainloop():
    while True:
        ships = [5, 4, 3, 3, 2]
        player_board = make_board()
        computer_board = computer_ships(make_board())
        try:
            for ship in ships:
                while True:
                    print_board(player_board)
                    coords = input("Where would you like to put your ship? (A1, B2, etc) ").strip().upper()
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

                    direction = input("What direction would you like to place your ship in? (V/H) ").strip().upper()
                    if direction not in ["V", "H"]:
                        raise ValueError

                    sucess = place_ship(player_board, row, number - 1, ship, direction)
                    if sucess:
                        print_board(player_board)
                        break
                    # iim assuming this is gonna work how i think it will, so if you enter a bad input, itll just continuously harass you until it gets a good one

                    else:
                        print("That interferes with on of your already placed ships! Choose a different spot!")

        except ValueError, IndexError:
            print("Please follow the instructions!")
            print("Your ship placement may not be fully on the board, or you entered a bad input! Note that when placing ships, we use a top-down, left-right method!")
            

# idk what igg will be so bye bye func

mainloop()