# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(temps):
    for i in range(len(temps)):
        if i+2 < len(temps):
            if temps[i+1] > temps[i] and temps[i+2] > temps[1]:
                return True
    return False