# Lab 04 Exercise 1: Above the Class Average

def count_above_average(marks):
    if len(marks) == 0:
        return 0

    average = sum(marks) / len(marks)
    count = 0

    for i in marks:
        if i > average:
            count += 1

    return count