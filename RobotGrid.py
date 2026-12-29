import random

w = 10 # random.randint(10,100)
h = 10 # random.randint(10,100)

hazard_spots = {}

for i in range(h):
    for j in range(w):
        hazard_spots[(i-1)*w+j] = False # does not contain a hazard

for i in range(w*h // 4): # 25% of the spots are hazards
    hazard_spots[(random.randint(0,h-1)-1)*w+random.randint(0,w-1)] = True # contains a hazard

robot_pos = [0,0] # (x,y) coords
look = ''

while True:

    if robot_pos == [0,0]:
        if (hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True) and (hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True) or (hazard_spots[0] == True):
            print("You lose.")
            break

        look = input("Where would you like to look? (D/R)")

        if look == 'D':
            if hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True:
                print("Don't move down.")
            else:
                robot_pos[1] += 1
        elif look == 'R':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True:
                print("Don't move right.")
            else:
                robot_pos[0] += 1
        else:
            break
    elif robot_pos == [w-1,0]:
        look = input("Where would you like to look? (D/L)")

        if look == 'D':
            if hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True:
                print("Don't move down.")
            else:
                robot_pos[1] += 1
        elif look == 'L':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]-1)] == True:
                print("Don't move left.")
            else:
                robot_pos[0] -= 1
        else:
            break
    elif robot_pos == [0,h-1]:
        look = input("Where would you like to look? (U/R)")

        if look == 'U':
            if hazard_spots[((robot_pos[1]-1)-1)*w+robot_pos[0]] == True:
                print("Don't move up.")
            else:
                robot_pos[1] -= 1
        elif look == 'R':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True:
                print("Don't move right.")
            else:
                robot_pos[0] += 1
        else:
            break
    elif robot_pos == [w-1,h-1]:
        look = input("Where would you like to look? (U/L)")

        if look == 'U':
            if hazard_spots[((robot_pos[1]-1)-1)*w+robot_pos[0]] == True:
                print("Don't move up.")
            else:
                robot_pos[1] -= 1
        elif look == 'L':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]-1)] == True:
                print("Don't move left.")
            else:
                robot_pos[0] -= 1
        else:
            break
    elif robot_pos[1] == 0:
        look = input("Where would you like to look? (D/L/R)")

        if look == 'D':
            if hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True:
                print("Don't move down.")
            else:
                robot_pos[1] += 1
        elif look == 'L':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]-1)] == True:
                print("Don't move left.")
            else:
                robot_pos[0] -= 1
        elif look == 'R':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True:
                print("Don't move right.")
            else:
                robot_pos[0] += 1
        else:
            break
    elif robot_pos[0] == 0:
        look = input("Where would you like to look? (U/D/R)")

        if look == 'U':
            if hazard_spots[((robot_pos[1]-1)-1)*w+robot_pos[0]] == True:
                print("Don't move up.")
            else:
                robot_pos[1] -= 1
        elif look == 'D':
            if hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True:
                print("Don't move down.")
            else:
                robot_pos[1] += 1
        elif look == 'R':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True:
                print("Don't move right.")
            else:
                robot_pos[0] += 1
        else:
            break
    elif robot_pos[0] == (w-1):
        look = input("Where would you like to look? (U/D/L)")

        if look == 'U':
            if hazard_spots[((robot_pos[1]-1)-1)*w+robot_pos[0]] == True:
                print("Don't move up.")
            else:
                robot_pos[1] -= 1
        elif look == 'D':
            if hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True:
                print("Don't move down.")
            else:
                robot_pos[1] += 1
        elif look == 'L':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]-1)] == True:
                print("Don't move left.")
            else:
                robot_pos[0] -= 1
        else:
            break
    elif robot_pos[1] == (h-1):
        look = input("Where would you like to look? (U/L/R)")

        if look == 'U':
            if hazard_spots[((robot_pos[1]-1)-1)*w+robot_pos[0]] == True:
                print("Don't move up.")
            else:
                robot_pos[1] -= 1
        elif look == 'L':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]-1)] == True:
                print("Don't move left.")
            else:
                robot_pos[0] -= 1
        elif look == 'R':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True:
                print("Don't move right.")
            else:
                robot_pos[0] += 1
        else:
            break
    else:
        look = input("Where would you like to look? (U/D/L/R)")

        if look == 'U':
            if hazard_spots[((robot_pos[1]-1)-1)*w+robot_pos[0]] == True:
                print("Don't move up.")
            else:
                robot_pos[1] -= 1
        elif look == 'D':
            if hazard_spots[((robot_pos[1]+1)-1)*w+robot_pos[0]] == True:
                print("Don't move down.")
            else:
                robot_pos[1] += 1
        elif look == 'L':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]-1)] == True:
                print("Don't move left.")
            else:
                robot_pos[0] -= 1
        elif look == 'R':
            if hazard_spots[(robot_pos[1]-1)*w+(robot_pos[0]+1)] == True:
                print("Don't move right.")
            else:
                robot_pos[0] += 1
        else:
            break