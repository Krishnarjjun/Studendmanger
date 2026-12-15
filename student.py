def add_student(name,marks,roll):#postional

    if not name:
        raise ValueError("name is req")
    if not marks:
        raise ValueError("marks is req")
    if not roll:
        raise ValueError("rol is req")
    if marks<0 or marks >100:
        raise ValueError("marks mustbe >0<100")
    return {
        'name': name,
        "marks":marks,
        "roll":roll
    }
def cal_grade(marks):
    if marks >= 90:
        return "A"
    elif marks>= 75:
        return "B"
    elif marks >= 60:
        return 'C'
    else:
        return "D"
    
    


