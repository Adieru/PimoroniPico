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

#If a key is pressed
'''
def CheckClick():

    ClickedKey = 1000

    for i in range(len(PadKeys) - 1):
        if(PadKeys[i].is_pressed()):
            ClickedKey = i

            return ClickedKey

    return 
'''

#Finds which key is pressed:
'''
def GetPressedKey():
    keyIndex = 00

    for key in PadKeys:
        if(key.is_pressed()):
            keyIndex = key

            return keyIndex
    return
'''
   
#Start function
def StartGame(): #Note only use it with the CheckClick function
    if(PadKeys[5].is_pressed() or PadKeys[6].is_pressed() or PadKeys[9].is_pressed() or PadKeys[10].is_pressed()):
        return True

    return False

def EndGame(): #Checks if there is draw or not
    global PlayerClick, Clicked_Keys
    PlayerClick = [0 for i in range(16)]
    Clicked_Keys = [False for i in range(16)]



#Checks if the player has clicked in the correct slot
'''
Range = []
for i in range(1, 13):
    if(i % 4 != 0):
        Range.append(i - 1)
'''

#Checks if pressed key is within the range
'''
def CheckRange():
    Clicked_Key = CheckClick()

    if(Clicked_Key in Range):
       #print("In Range")
       return True

    #print("Not Range")
    return False   
'''

#Set the board to 'X'
def SetX(ColorOne, ColorTwo):
    #The 'X'
    keypad[0, 0].color = ColorOne
    keypad[1, 1].color = ColorOne
    keypad[2, 2].color = ColorOne
    keypad[3, 3].color = ColorOne

    keypad[0, 3].color = ColorOne
    keypad[1, 2].color = ColorOne
    keypad[2, 1].color = ColorOne
    keypad[3, 0].color = ColorOne

    #The background
    keypad[0, 1].color = ColorTwo
    keypad[0, 2].color = ColorTwo
    keypad[3, 1].color = ColorTwo
    keypad[3, 2].color = ColorTwo

    keypad[1, 0].color = ColorTwo   
    keypad[2, 0].color = ColorTwo
    keypad[1, 3].color = ColorTwo
    keypad[2, 3].color = ColorTwo

#Clears the board:
def ClearBoard():
    keypad.color = CLEAR

def VertCheck():

    weights = [0, 0, 0, 0]
    
    for i in range(0, 16, 4):
        #print(f"Checked Col {i}")

        for j in range(4):

            #print(Clicked_Keys[i + j], PlayerClick[i + j])

            if(Clicked_Keys[i + j]):
                weights[int(i/4)] += (PlayerClick[i + j])
                #print("Row", i, "=" , weights[int(i/4)])

        if(weights[int(i/4)] == 4 or weights[int(i/4)] == 20):
            return True
               

    return False

def HorizonCheck():

    weights = [0, 0, 0, 0]

    for i in range(4):
        #print(f"Checked Row {i}")

        for j in range(4):
            #print(PlayerClick[i + (j*4)])
            if(Clicked_Keys[i + (j * 4)]):
                weights[i] += PlayerClick[i + (j * 4)]
                #print("Col", i, "=", weights[i])
        
        if(weights[i] == 4 or weights[i] == 20):
            return True

    return False

def DiagCheck():

    weights_right = 0
    weights_left = 0

    for i in range(0, 16, 5):

        weights_left += PlayerClick[i]
        #print(f"Left weight: {weights_left}")

    for i in range(3, 13, 3):
        weights_right += PlayerClick[i]
        #print(f"Right weight: {weights_right}")

     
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

def Main():
    GameLoop = True
    Start = False
    IsPlayerOne = False
    
    turns = 0

    #The main loop for the game
    while True:

        '''
        for key in keypad.keys:
            if key.is_pressed():

                colour_index = (colour_index + 1) % 5
                next_colour = colours[(colour_index + 1) % 7]
                key.color = next_colour

                for i in range(0, 4):
                    if key.x + i < 4:
                        light_key = keypad[(key.x + i), key.y]
                        light_key.color = next_colour

                    if key.x - i > -1:
                        light_key = keypad[(key.x - i), key.y]
                        light_key.color = next_colour

                    if key.y + i < 4:
                        light_key = keypad[key.x, (key.y+i)]
                        light_key.color = next_colour

                    if key.y + i > -1:
                        light_key = keypad[key.x, (key.y-i)]
                        light_key.color = next_colour

                    time.sleep(0.1)

                for i in range(0, 4):
                    if key.x + i < 4:
                        light_key = keypad[(key.x + i), key.y]
                        light_key.color = CLEAR

                    if key.x - i > -1:
                        light_key = keypad[(key.x - i), key.y]
                        light_key.color = CLEAR

                    if key.y + i < 4:
                        light_key = keypad[key.x, (key.y+i)]
                        light_key.color = CLEAR

                    if key.y + i > -1:
                        light_key = keypad[key.x, (key.y-i)]
                        light_key.color = CLEAR

                    time.sleep(0.1)

                print(light_key.x, light_key.y)

        time.sleep(0.1)

'''
        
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
                        print("Green")
                        IsPlayerOne = False
                        #Set status to player click
                        PlayerClick[i] = 1
                        #Set Color to green
                        keys.color = GREEN

                    else:
                        print("Red")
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
                        SetX(RED, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(RED, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(RED, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(RED, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(RED, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)

                    else:
                        SetX(GREEN, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(GREEN, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(GREEN, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(GREEN, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                        SetX(GREEN, BLUE)
                        time.sleep(0.5)
                        ClearBoard()
                        time.sleep(0.5)
                    Start = False
                    EndGame()


                #Draw Condition
                if(turns == MAX_TURNS):

                    SetX(RED, GREEN)
                    time.sleep(0.5)
                    ClearBoard()
                    time.sleep(0.5)
                    SetX(GREEN, RED)
                    time.sleep(0.5)
                    ClearBoard()
                    time.sleep(0.5)
                    SetX(RED, GREEN)
                    time.sleep(0.5)
                    ClearBoard()
                    time.sleep(0.5)
                    SetX(GREEN, RED)
                    time.sleep(0.5)
                    ClearBoard()
                    time.sleep(0.5)
                    SetX(RED, GREEN)
                    time.sleep(0.5)
                    ClearBoard()
                    time.sleep(0.5)

                    EndGame()
                    turns = 0
                    Start = False
             
                         

Main()

