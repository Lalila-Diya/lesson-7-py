u=int(input("Enter the number of units consumed:"))

if(u<50):
    amount=u*2.60
    surcharge=25
elif(u<=100):
    amount=130+((u-50)*3.25)
    surcharge=35
elif(u<=200):
    amount=130+162.50+((u-100)*5.26)
else:
    amount=130+162.50+526+((u-200)*8.45)
    surcharge=75