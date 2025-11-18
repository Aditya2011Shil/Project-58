first_number=int(input("Enter the first number: "))
second_number=int(input("Enter the second number: "))
third_number=int(input("Enter the third number: "))
Grater=max(first_number,second_number,third_number)

while True:
    if Grater%first_number==0 and Grater%second_number==0 and Grater%third_number==0:
        print("LCM is :" ,Grater)
        break
    Grater =Grater+1