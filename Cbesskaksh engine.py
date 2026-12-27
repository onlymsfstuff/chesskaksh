"""
chess engine
designed to play a local game between two people but will soon be replaced by a bot vs player
"""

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

# time to make a dictionary for every location on the board
# corresponds to the array locationsd
# eg. for location "g6" it would point to Board[2][7]
BoardLocations = {
    #;etters
    "a":1,
    "b":2,
    "c":3,
    "d":4,
    "e":5,
    "f":6,
    "g":7,
    "h":8,
    #mumbers
    "1":7,
    "2":6,
    "3":5,
    "4":4,
    "5":3,
    "6":2,
    "7":1,
    "8":0
}
    

"""
this is for chess piece moveement
i'm starting to do the standard algebraic notations for the piece movement
because ai's traianing data is from lichess, and lichess uses standard algebraic notation in their pgn files
will be tricky, but best to start at all
"""

def moveit(move):    
    # black or white's turn?
    if Count % 2 == 0:
        WhiteTurn = False
    else:
        WhiteTurn = True
    #end
    
    FirstOneFound = False
    origin = "notfound"
    destination = "notfound"
    piece = "notfound"
    castle = False
    
    # this one's for castling
    if move == "O-O-O":
        if WhiteTurn == True:
            destination = "a1"
            piece = "King"
            castle = True
        else:
            destination = "a8"
            piece = "King"
            castle = True
    elif move == "O-O":
        if WhiteTurn == True:
            destination = "h1"
            piece = "King"
            castle = True
        else:
            destination = "h8"
            piece = "King"
            castle = True
            
            
    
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
            #next Outer2   
        #next Inner
    #next outer1
    
        
            
            


#to print the board on the terminal
def PrintBoard():
    for Row in range(9):
        for Column in range(9):
            print(Board[Row][Column], end="\t")
        print()


Count = 1
GameOver = False
while GameOver == False:
    PrintBoard()
    #black or white's turn?
    if Count % 2 == 0:
        #even
        print("Black's Turn")
        piece = input("Enter your desired piece's location : ")
    else:
        #odd
        print("White's Turn")
        piece = input("Enter your desired piece's location : ")
    
