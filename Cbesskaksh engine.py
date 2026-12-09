# chess engine
# designed to play a local game between two people but will soon be replaced by a bot vs player

"""
white pieces - ♔♕♖♗♘♙
black pieces - ♚♛♜♝♞♟
"""

# initialise board
Board = [["_" for Column in range(9)] for Row in range(9)]

# initialise pieces and letters to array 
Board[8][0] = " "
Board[7][0] = "1"
Board[6][0] = "2"
Board[5][0] = "3"
Board[4][0] = "4"
Board[3][0] = "5"
Board[2][0] = "6"
Board[1][0] = "7"
Board[0][0] = "8"

Board[8][1] = "A"
Board[8][2] = "B"
Board[8][3] = "C"
Board[8][4] = "D"
Board[8][5] = "E"
Board[8][6] = "F"
Board[8][7] = "G"
Board[8][8] = "H"

Board[7][1] = "♖"
Board[7][2] = "♘"
Board[7][3] = "♗"
Board[7][4] = "♕"
Board[7][5] = "♔"
Board[7][6] = "♗"
Board[7][7] = "♘"
Board[7][8] = "♖"

Board[0][1] = "♜"
Board[0][2] = "♞"
Board[0][3] = "♝"
Board[0][4] = "♛"
Board[0][5] = "♚"
Board[0][6] = "♝"
Board[0][7] = "♞"
Board[0][8] = "♜"

for Column in range(1,9):
    Board[6][Column] = "♙"

for Column in range(1,9):
    Board[1][Column] = "♟"

#end

def PrintBoard():
    for Row in range(9):
        for Column in range(9):
            print(Board[Row][Column], end="\t")
        print()

def Facebookforchesspieces(piece):
    
    """
    piece movement protocol
    
    Pawn = 1
    Bishop = 2
    Rook = 3
    Knight = 4
    Queen = 5
    King = 6
    
    Invalid Selection = 0
    
    White = 1
    Black - 2
    """
    
    match piece:
        #invalid
        case "_" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | " " | "A" | "B" | "C" | "D" | "E" | "F" | "G" | "H":
            protocol = 0
            colour = 0
         #white
        case "♙":
            protocol = 1
            colour = 1
        case "♗":
            protocol = 2
            colour = 1
        case "♖":
            protocol = 3
            colour = 1
        case "♘":
            protocol = 4
            colour = 1
        case "♕":
            protocol = 5
            colour = 1
        case "♔":
            protocol = 6
            colour = 1
        #black
        case "♟":
            protocol = 1
            colour = 2
        case "♝":
            protocol = 2
            colour = 2
        case "♜":
            protocol = 3
            colour = 2
        case "♞":
            protocol = 4
            colour = 2
        case "♛":
            protocol = 5
            colour = 2
        case "♚":
            protocol = 6
            colour = 2
    return protocol, colour
            
            
Count = 1
GameOver = False
while GameOver == False:
    PrintBoard()
    if Count % 2 == 0:
        #even
        print("Black's Turn")
        piece = input("Enter your desired piece's location : ")
    else:
        #odd
        print("White's Turn")
        piece = input("Enter your desired piece's location : ")
    