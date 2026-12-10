# Lab 03 Exercise 5: Race Overtake Detector

def find_position(checkpoint, car_number):
    for i in range(len(checkpoint)):
        if checkpoint[i] == car_number:
            return i

    return -1

def did_overtake(checkpoint1, checkpoint2, car1, car2):
    position1 = find_position(checkpoint1, car1)
    position2 = find_position(checkpoint1, car2)

    position3 = find_position(checkpoint2, car1)
    position4 = find_position(checkpoint2, car2)

    if position1 > position2 and position3 < position4:
        return True
    else:
        return False
    