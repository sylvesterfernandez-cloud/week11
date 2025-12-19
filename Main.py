name=input("Student's name")
#Grade
grade=int(input("Test Score"))



if grade<0 or grade>100:
    print("inavlid grade")
else:
    if grade>80:
        print("A")
    elif grade>70:
        print("B")
    elif grade>50:
        print("C")
    else:
        print("F")

