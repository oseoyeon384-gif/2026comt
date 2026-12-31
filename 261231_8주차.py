def sumbit_assignment(on_time, late_min, has_comment, penalty):
    score = 100

    if on_time == False:
        if late_min <= 30:
            score = score - 10
        else:
            score = score - 30

    if has_comment == False:
        score = score - 20

    if penalty > 10:
        penalty = 10
    score = score - penalty

    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

print(sumbit_assignment(True, 0, True, 8))
print(sumbit_assignment(True, 0, False, 0))
print(sumbit_assignment(False, 60, True, 0))
print(sumbit_assignment(False, 20, False, 5))
print(sumbit_assignment(False, 60, False, 10))