import math
def time_to_minutes(hour, minutes):
    total_minutes = (hour*60) + minutes
    return total_minutes

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee

# Car 1
plate1 = "WXY 1234"
entry_hour1 = 8
entry_minute1 = 50
exit_hour1 = 9
exit_minute1 = 2

entry1 = time_to_minutes(entry_hour1, entry_minute1)
exit1 = time_to_minutes(exit_hour1, exit_minute1)
minutes_parked1 = exit1 - entry1

fee1 = calculate_parking_fee(minutes_parked1)

print(f"{plate1}: {minutes_parked1} min, RM{fee1:.2f}")

# Car 2
plate2 = "BKT 88"
entry_hour2 = 10
entry_minute2 = 0
exit_hour2 = 12
exit_minute2 = 30

entry2 = time_to_minutes(entry_hour2, entry_minute2)
exit2 = time_to_minutes(exit_hour2, exit_minute2)
minutes_parked2 = exit2 - entry2

fee2 = calculate_parking_fee(minutes_parked2)

print(f"{plate2}: {minutes_parked2} min, RM{fee2:.2f}")

# Car 3
plate3 = "SAB 7701"
entry_hour3 = 9
entry_minute3 = 15
exit_hour3 = 20
exit_minute3 = 40

entry3 = time_to_minutes(entry_hour3, entry_minute3)
exit3 = time_to_minutes(exit_hour3, exit_minute3)
minutes_parked3 = exit3 - entry3

fee3 = calculate_parking_fee(minutes_parked3)

print(f"{plate3}: {minutes_parked3} min, RM{fee3:.2f}")