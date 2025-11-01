mark1 = int(input("first number:"))
mark2 = int(input("second number:"))
mark3 = int(input("third number:"))
mark4 = int(input("fourth number:"))
mark5 = int(input("fith number:"))

sum = mark1 + mark2 + mark3 + mark4 + mark5

aver = sum/5

if aver >=91 and aver<=100:
    print("A1")
elif aver >=81 and aver<=90:
    print("A2")
elif aver >=71 and aver<=80:
    print("B1")
elif aver >=61 and aver<=70:
    print("B2")
elif aver >=51 and aver<=60:
    print("C1")
elif aver >=41 and aver<=50:
    print("C2")
elif aver >=21 and aver<=30:
    print("E1")
elif aver >=11 and aver<=10:
    print("E2")
else:
    print("F")