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
        try:
            coords = input("Where would you like to put yout ship? ").strip()
            letter = coords[0].upper()
            number = int(coords[1]) - 1
        except ValueError:
            pass

def iii():
    pass

board = make_board()
board = computer_ships(board) # this makes it sound like the computer is shipping a board
print_board(board)