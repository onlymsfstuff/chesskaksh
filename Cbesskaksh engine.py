"""
chess engine
designed to play a local game between two people but will soon be replaced by a bot vs player
"""

"""
white Pieces - ♔♕♖♗♘♙
black Pieces - ♚♛♜♝♞♟
"""

# initialise board
Board = [["_" for Column in range(9)] for Row in range(9)]

# initialise Pieces and letters to array 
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
    

Count = 1

"""
this is for chess Piece Movement
i'm starting to do the standard algebraic notations for the Piece Movement
because ai's traianing data is from lichess, and lichess uses standard algebraic notation in their pgn files
will be tricky, but best to start at all
"""

def MoveIt(Move):    
    # black or white's turn?
    if Count % 2 == 0:
        WhiteTurn = False
    else:
        WhiteTurn = True
    #end
    
    FirstLocationFound = False
    SecondLocationFound = False
    Origin = "notfound"
    Destination = "notfound"
    Piece = "notfound"
    Castle = False
    GameEnd = False
    Check = False
    Promotion = False
    PromotionPiece = "notfound"
    
    # this one's for castling
    # identifies long or short caastle
    # caannot use simple if statement because of extra statements that can be added, eg. O-O-O+
    Ocount = 0
    if Move[0:1] == "O":
        for Index in range(1,len(Move)+1):
            if Move[Index - 1:Index] == "O":
                Ocount = Ocount + 1
        #next Index
        if Ocount == 3:
            if WhiteTurn == True:
                Destination = "c1"
                Castle = True
            else:
                Destination = "c8"
                Castle = True
        elif Ocount == 2:
            if WhiteTurn == True:
                Destination = "g1"
                Castle = True
            else:
                Destination = "g8"
                Castle = True
                
    # this part checks Origin and Destination
    for Index in range(1,len(Move)):
        if FirstLocationFound == True:
            if Move[Index - 1:Index + 1] in ("a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "b1", "b2", "b3", "b4", "b5", "b6", "b7", "b8", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "d8", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "g8", "h1", "h2", "h3", "h4", "h5", "h6", "h7", "h8"):
                Origin = Destination
                Destination = Move[Index - 1:Index + 1]
                SecondLocationFound = True
        elif Move[Index - 1:Index + 1] in ("a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "b1", "b2", "b3", "b4", "b5", "b6", "b7", "b8", "c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8", "d1", "d2", "d3", "d4", "d5", "d6", "d7", "d8", "e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "g1", "g2", "g3", "g4", "g5", "g6", "g7", "g8", "h1", "h2", "h3", "h4", "h5", "h6", "h7", "h8"):
            Destination = Move[Index - 1:Index + 1]
            FirstLocationFound = True
    #next Index
    
    #promotions
    for Index in range(1, len(Move) + 1):
        if Move[Index - 1:Index] == "=":
            Promotion = True
            
            match Move[Index:Index + 1]:
                case "K":
                    PromotionPiece = "King"
                case "Q":
                    PromotionPiece = "Queen"
                case "R":
                    PromotionPiece = "Rook"
                case "B":
                    PromotionPiece = "Bishop"
                case "N":
                    PromotionPiece = "Knight"
            #endcase
    
    #Piece identification
    match Move[0:1]:
        case "K":
            Piece = "King"
        case "Q":
            Piece = "Queen"
        case "R":
            Piece = "Rook"
        case "B":
            Piece = "Bishop"
        case "N":
            Piece = "Knight"
        case "O": # castling
            Piece = "King" 
        case _:
            Piece = "Pawn"
    #endcase
    
    #checks and game end recognition
    #note - not checking for captures because we don't need to
    for Index in range(1,len(Move)+1):
        if Move[Index - 1:Index + 1] == "*":
            GameEnd = True
        elif Move[Index - 1:Index + 1] == "+":
            Check = True
        elif Move[Index - 1:Index + 1] == "#":
            Check = True
            GameEnd = True
    #next Index
    
    # if first loctaion found but origin row or column missed
    if SecondLocationFound == False:
        Move = Move.split(Destination)[0].replace("x", "")
        for Index in range(1, 3):
            match Move[Index - 1:Index]:
                case "K":
                    Move = Move[Index:]
                case "Q":
                    Move = Move[Index:]
                case "R":
                    Move = Move[Index:]
                case "B":
                    Move = Move[Index:]
                case "N":
                    Move = Move[Index:]
                
            if Move != "":
                Origin = Move
            #endcase
        
    return Origin, Destination, Piece, Castle, GameEnd, Check, Promotion, PromotionPiece
#end
            
#to print the board on the terminal
def PrintBoard():
    for Row in range(9):
        for Column in range(9):
            print(Board[Row][Column], end="\t")
        print()
#end

GameOver = False
pgnTurn = 0
pgnContents = ""
while GameOver == False:
    PrintBoard()
    print("Welcome to Chesskaksh Local Mode!")
    print("All moves must be declared in Standard Algebraic Notation.")
    print("Also, at this current time, there is no error checking.")
    print("Good Luck!")
    
    # this will be used to add move numbers in the pgn file
    if Count % 2 != 0:
        pgnTurn = pgnTurn + 1
        pgnContents = pgnContents + str(pgnTurn) + ". "
    #black or white's turn?
    if Count % 2 == 0:
        #even
        print("Black's Turn")
        Move = input("Enter Move : ")
    else:
        #odd
        print("White's Turn")
        Move = input("Enter your desired Piece's location : ")
    
    Origin, Destination, Piece, Castle, GameEnd, Check, Promotion, PromotionPiece = MoveIt(Move)