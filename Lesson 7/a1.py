m_cause=str(input("Do you have a medical cause?:- Type 'Y' or 'N' :"))

if m_cause == 'Y':
    print("Yes you are allowed to give the exams")
else:
    attendance=int(input("Enter your attendance percentage:  "))
    if attendance >= 75:
        print("You are allowed")
    else:
        print("You are not allowed")
        