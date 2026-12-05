import random

# so i dont fully remember how battleship works, so a decent part of this is gonna be trial and error
# main things are: x*x grid, 6-8 (??) ships, ships cannot be touching eachother (might ignore that rule)
# NOTE ctrl space makes random stuff show up????????? gottta love learning stuff everyday
# ship lengths of 5, 4, 3, 3, 2

def make_board():
    board = []
    for row in range(10):
        board.append(["-"] * 10) # ok it was working how i thought it would bc my dumbah made the box just append one time lmao
    return board 

def print_board(board):
    print("     1   2   3   4   5   6   7   8   9  10")
    print("   ┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐") # finding the matching set for this was the biggest pain ever
    letters = "ABCDEFGHIJ"
    letternum = 0
    for row in board:
        print(" ", letters[letternum],*row, "")
        letternum += 1

def validate_ship_placement():
    pass

def iii():
    pass
print_board(make_board())