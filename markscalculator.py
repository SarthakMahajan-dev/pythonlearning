#this program tells ur grade according to ur marks

marks = int(input("Enter your marks (0-100): "))

if marks > 100 or marks < 0:
    print("stop lying..")
elif marks >= 85:
    print("A! brilliant!")
elif marks >= 70:
    print("A- still great!")
elif marks >= 50:
    print("B, good job!")
elif marks >= 45:
    print("barely passed!")
else:
    print("failed. repeat this class")
