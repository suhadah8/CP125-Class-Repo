# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, current_station):
    for i in range(len(stations)):
        if stations[i] == current_station:
            return i
    
    return -1

def count_stops(stations, start, end):
    start = find_station(stations, start)
    end = find_station(stations, end)

    if start == -1 or end == -1:
        return -1

    if end > start:
        return end - start
    else:
        return start - end