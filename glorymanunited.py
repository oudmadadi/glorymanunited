emtiazha = []
i = 0
while i < 38:
    emtiaz = int(input("Enter Point: "))
    if (emtiaz == 0) or (emtiaz == 1) or (emtiaz == 3):
        emtiazha.append(emtiaz)
        i += 1
    else:
        print ("Invalid Number!")
bordha = 0
mosaviha = 0
bakhtha = 0
for emtiaz in emtiazha:
    if emtiaz == 3:
        bordha += 1
    elif emtiaz == 1:
        mosaviha += 1
    elif emtiaz == 0:
        bakhtha += 1
total_emtiaz = 0
for emtiaz in emtiazha:
    if (emtiaz == 0) or (emtiaz == 1) or (emtiaz == 3):
        total_emtiaz += emtiaz
print (f"total points: {total_emtiaz}")
print (f"wins: {bordha}")
print (f"draws: {mosaviha}")
print (f"loses: {bakhtha}")