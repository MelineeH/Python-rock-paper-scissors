# 0 - qar
# 1 - mkrat
# 2 - tuxt

import random 

materials = ["qar", "mkrat", "tuxt"]
score = [0,0]

while True:
    comp = random.randint(0,2)
    user = int(input("Your turn 0, 1, 2: "))
    print(f"{materials[comp]} - {materials[user]}")
    if (comp == 0 and user == 2) or \
        (comp == 1 and user == 0) or \
        (comp == 2 and user == 1):
        score[1] += 1
        print("\033[92mYou won\033[0m")
    elif (comp == 0 and user == 1) or \
        (comp == 1 and user == 2) or \
        (comp == 2 and user == 0):
        score[0] += 1
        print("\033[91mYou lose\033[0m")
    else:
        print("\033[93mdraw\033[0m")
    print(f"\033[94mComp {score[0]} : {score[1]} User\033[0m")
    
