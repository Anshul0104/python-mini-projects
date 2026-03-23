# card_no = "5610591081018251"
card_no = input("Enter 16 digit credit card number: ")

number = list(card_no)

odd_sum = 0
even_sum = 0
double_list = []
for i,val in enumerate(number):
    if i%2 !=0:
        odd_sum=odd_sum+int(val)
    else:
        val=2*int(val)
        double_list.append(val)

double_string = ""
for x in double_list:
    double_string+=str(x)
double_list = list(double_string)
for x in double_list:
    even_sum=even_sum+int(x)

# print("Sum of Odd index : "+str(odd_sum))
# print("Sum of Evem index : "+str(even_sum))
net_sum = odd_sum+even_sum
if net_sum%10==0:
    print('valid card')
else:
    print('Invalid card')
