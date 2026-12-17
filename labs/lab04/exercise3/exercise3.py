# Lab 04 Exercise 3: Tanks to Refill
def get_tanks_to_refill(tank_level, capacity):
    refill = []

    for i in range(len(tank_level)):
        if tank_level[i] < ( capacity / 4 ):
            refill.append(i)

    return refill