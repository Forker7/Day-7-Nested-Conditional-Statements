medical = str(input("Enter Your Medical Cause(yes/no):"))
if medical == "no":
    attend = int(input("Enter Your Attendance Percent:"))
    if attend > 75:
        print("Your Allowed for Exam due to attendance")

    else:
        print("Your NOT Allowed for Exam ")

else:
    print("Your Allowed for Exam due to medical cause")
 