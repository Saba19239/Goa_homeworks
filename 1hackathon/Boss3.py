# Task Boss 3
def passwordChecker(password):
    up = 0
    lo = 0
    dig = 0
    for i in password:
        if i == i.upper():
            up += 1
        elif i == i.lower():
            lo += 1
        elif i in '1234567890':
            dig += 1

    if len(password) < 6:
        return ("Weak")
    elif len(password) >=6 and dig >= 1 and up  >= 1 or lo >= 1:
        return ("Medium")
    elif len(password) > 8 and dig in up >= 1 and lo >= 1:
        return("Hard")