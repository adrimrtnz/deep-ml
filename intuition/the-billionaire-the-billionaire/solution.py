def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    print(salaries)
    salaries.sort()
    n = len(salaries)
    print(salaries)
    print(n, salaries[int(n / 2)])
    if n % 2 == 1:
        return salaries[int(n / 2)]
    print("Par", salaries, salaries[int((n-1) / 2)], salaries[int((n + 1) / 2)])
    return (salaries[int((n-1) / 2)] + salaries[int((n + 1) / 2)]) / 2