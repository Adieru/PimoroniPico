from ast import Break
from token import STAR
from tracemalloc import start
from rgbkeypad import RGBKeypad
import time

keypad = RGBKeypad()

keypad.color = (0,0,0)

WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
PINK = (255, 192, 203)
CLEAR = (0, 0, 0)

colours = [RED, GREEN, BLUE, YELLOW, PURPLE, WHITE]
MAX_TURNS = 16

colour_index = 0

PlayerClick = [0 for i in range(16)] #If it is 0, then it hasnt been clicked, if 1 then player one and 2 then player 2
Clicked_Keys = [False for i in range(16)]

#Keys index
PadKeys = []
for i in range(4):
    for j in range(4):

        PadKeys.append(keypad[i, j])
   
#Start function
def StartGame(): #Note only use it with the CheckClick function
    if(PadKeys[5].is_pressed() or PadKeys[6].is_pressed() or PadKeys[9].is_pressed() or PadKeys[10].is_pressed()):
        return True

    return False

def EndGame(): #Resets the board
    global PlayerClick, Clicked_Keys
    PlayerClick = [0 for i in range(16)]
    Clicked_Keys = [False for i in range(16)]

#Clears the board:
def ClearBoard():
    keypad.color = CLEAR

def VertCheck():

    weights = [0, 0, 0, 0]
    
    for i in range(0, 16, 4):
        for j in range(4):

            if(Clicked_Keys[i + j]):
                weights[int(i/4)] += (PlayerClick[i + j])

        if(weights[int(i/4)] == 4 or weights[int(i/4)] == 20):
            return True
               

    return False

def HorizonCheck():

    weights = [0, 0, 0, 0]

    for i in range(4):
        for j in range(4):

            if(Clicked_Keys[i + (j * 4)]):
                weights[i] += PlayerClick[i + (j * 4)]
        
        if(weights[i] == 4 or weights[i] == 20):
            return True

    return False

def DiagCheck():

    weights_right = 0
    weights_left = 0

    for index in range(0, 16, 5):

        weights_left += PlayerClick[index]

    for indexTwo in range(3, 13, 3):
        weights_right += PlayerClick[indexTwo]
     
    if(weights_left == 4 or weights_left == 20):
        return True
    if(weights_right == 4 or weights_right == 20):
        return True

    return False

#Win condition
def CheckWin():

    if(HorizonCheck()):
        return True
    if(VertCheck()):
        return True
    if(DiagCheck()):
        return True

    return False


def SetO(ColorOne, ColorTwo):
    #Upper
    PadKeys[0].color = ColorOne
    PadKeys[1].color = ColorOne
    PadKeys[2].color = ColorOne
    PadKeys[3].color = ColorOne

    #Right
    PadKeys[7].color = ColorOne
    PadKeys[11].color = ColorOne

    #Left
    PadKeys[4].color = ColorOne
    PadKeys[8].color = ColorOne

    #Bottom
    PadKeys[12].color = ColorOne
    PadKeys[13].color = ColorOne
    PadKeys[14].color = ColorOne
    PadKeys[15].color = ColorOne

    #Middle
    PadKeys[5].color = ColorTwo
    PadKeys[6].color = ColorTwo
    PadKeys[9].color = ColorTwo
    PadKeys[10].color = ColorTwo

#Set the board to 'X'
def SetX(ColorOne, ColorTwo):
    #The 'X'
    PadKeys[0].color = ColorOne
    PadKeys[5].color = ColorOne
    PadKeys[10].color = ColorOne
    PadKeys[15].color = ColorOne

    PadKeys[3].color = ColorOne
    PadKeys[6].color = ColorOne
    PadKeys[9].color = ColorOne
    PadKeys[12].color = ColorOne

    #The background
    PadKeys[1].color = ColorTwo
    PadKeys[2].color = ColorTwo

    PadKeys[7].color = ColorTwo
    PadKeys[11].color = ColorTwo

    PadKeys[4].color = ColorTwo
    PadKeys[8].color = ColorTwo

    PadKeys[13].color = ColorTwo
    PadKeys[14].color = ColorTwo

def EndAnimation(Color1, Color2):
        SetX(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()
        time.sleep(0.5)
        SetX(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()
        time.sleep(0.5)
        SetX(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()
        time.sleep(0.5)
        SetX(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()
        time.sleep(0.5)
        SetX(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()
        time.sleep(0.5)

        SetO(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()
        time.sleep(0.5)
        SetO(Color1, Color2)
        time.sleep(0.5)
        ClearBoard()

def Main():
    Start = False
    IsPlayerOne = False
    
    turns = 0

    #The main loop for the game
    while True:

        for i, keys in enumerate(PadKeys):

            if(keys.is_pressed()):

                if(Start != True and StartGame()):
                    #Player
                    Start = True
                    IsPlayerOne = True
                    #Board
                    SetX(PURPLE, GREEN)
                    time.sleep(1)
                    ClearBoard()

                elif(Start == True and Clicked_Keys[i] != True):
                    if(IsPlayerOne == True):
                        IsPlayerOne = False
                        #Set status to player click
                        PlayerClick[i] = 1
                        #Set Color to green
                        keys.color = GREEN

                    else:
                        IsPlayerOne = True
                        #Set status in player click
                        PlayerClick[i] = 5
                        #Set Color to red
                        keys.color = RED
                   
                    Clicked_Keys[i] = True
                    time.sleep(0.8)
                    turns += 1
                                       
                if(CheckWin()):
                    if(IsPlayerOne):
                        EndAnimation(RED, BLUE)

                    else:
                        EndAnimation(GREEN, BLUE)

                    Start = False
                    EndGame()


                #Draw Condition
                if(turns == MAX_TURNS):

                    EndAnimation(RED, GREEN)
                    EndAnimation(GREEN, RED)

                    EndGame()
                    turns = 0
                    Start = False
             
Main()

