  GNU nano 8.7.1                                                             scores.py
def total_scores(students):
    totals = []
#    total = 0
    for marks in students:
        total = 0
        for mark in marks:
            total += mark
        totals.append(total)
    return totals
