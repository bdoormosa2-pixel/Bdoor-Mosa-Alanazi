Age = int(input("Inter your age : "))
Job = input("Do you have a job? : ")
Monthly_income = int(input("What your salary in SAR : "))
if 21 <= Age <= 65 :
    if Job == "Yes":
        if Monthly_income >= 5000:
            print("Approved")
        elif  3000 < Monthly_income < 4999:
            print("Approved with conditions")
        else:
            print("Rejected: low income")
    elif Job == "No":
        print("Rejected: no job")
else:
    print("Rejected: age not eligible")
    