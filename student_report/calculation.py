import math

def calculate_total(marks):
    return sum(marks)

def calculate_percentage(total, subjects):
    return total / subjects

def calculate_grade(percent):
    if percent >= 90:
        return "A+"
    elif percent >= 75:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    else:
        return "Fail"
