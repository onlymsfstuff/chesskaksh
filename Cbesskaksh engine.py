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

"""
this is for chess piece moveement
i'm starting to do the standard algebraic notations for the piece movement
because ai's traianing data is from lichess, and lichess uses standard algebraic notation in their pgn files
will be tricky, but best to start at all
"""

def moveit(move):
    # first i'll make a variable for every chess piece location
    a1 = Board[7][1]
    b1 = Board[7][2]
    c1 = Board[7][3]
    d1 = Board[7][4]
    e1 = Board[7][5]
    f1 = Board[7][6]
    g1 = Board[7][7]
    h1 = Board[7][8]
    
    a2 = Board[6][1]
    b2 = Board[6][2]
    c2 = Board[6][3]
    d2 = Board[6][4]
    e2 = Board[6][5]
    f2 = Board[6][6]
    g2 = Board[6][7]
    h2 = Board[6][8]
    
    a3 = Board[5][1]
    b3 = Board[5][2]
    c3 = Board[5][3]
    d3 = Board[5][4]
    e3 = Board[5][5]
    f3 = Board[5][6]
    g3 = Board[5][7]
    h3 = Board[5][8]
    
    a4 = Board[4][1]
    b4 = Board[4][2]
    c4 = Board[4][3]
    d4 = Board[4][4]
    e4 = Board[4][5]
    f4 = Board[4][6]
    g4 = Board[4][7]
    h4 = Board[4][8]
    
    a5 = Board[3][1]
    b5 = Board[3][2]
    c5 = Board[3][3]
    d5 = Board[3][4]
    e5 = Board[3][5]
    f5 = Board[3][6]
    g5 = Board[3][7]
    h5 = Board[3][8]

    a6 = Board[2][1]
    b6 = Board[2][2]
    c6 = Board[2][3]
    d6 = Board[2][4]
    e6 = Board[2][5]
    f6 = Board[2][6]
    g6 = Board[2][7]
    h6 = Board[2][8]

    a7 = Board[1][1]
    b7 = Board[1][2]
    c7 = Board[1][3]
    d7 = Board[1][4]
    e7 = Board[1][5]
    f7 = Board[1][6]
    g7 = Board[1][7]
    h7 = Board[1][8]

    a8 = Board[0][1]
    b8 = Board[0][2]
    c8 = Board[0][3]
    d8 = Board[0][4]
    e8 = Board[0][5]
    f8 = Board[0][6]
    g8 = Board[0][7]
    h8 = Board[0][8]
    # end of the pieces
    
    # black or white's turn?
    if Count % 2 == 0:
        WhiteTurn = False
    else:
        WhiteTurn = True
    #end
    
    FirstOneFound = False
    origin = "notfound"
    destination = "notfound"
    # this part checks origin and destination
    for Outer1 in range(1,9):
        # this is to determine the letter in the location
        match Outer1:
            case 1:
                location = "a"
            case 2:
                location = "b"
            case 3:
                location = "c"
            case 4:
                location = "d"
            case 5:
                location = "e"
            case 6:
                location = "f"
            case 7:
                location = "g"
            case 8:
                location = "h"
        #endcase
            # this is to determine the number in the location
        for Inner in range(1,9):
            location = location + str(Inner)
            
            #now to find the locations
            for Outer2 in range(1,len(move)):
                if move[Outer2 - 1:Outer2] == location:
                    
                    if FirstOneFound == True:
                        Origin = Destination
                        Destination = location
                    else:
                        Destination = location
                        FirstOneFound = True
                        
        #next Inner
            
        
            
            



def PrintBoard():
    for Row in range(9):
        for Column in range(9):
            print(Board[Row][Column], end="\t")
        print()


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
    