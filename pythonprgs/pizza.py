customer = input("Are you a student (yes/no): ").lower()
print(type(customer))
t_amount = (int(input("Enter Ticket amount :")))
n_ticket = (int(input("Enter no.of Tickets :")))
if customer == "yes":
    if t_amount > 500 and n_ticket >= 2:
        print("Free Popcorn")
    else:
        print("No Offer")          
else:
    if t_amount >= 1000 and n_ticket >=5:
        print("Free Popcorn") 
    else:
        print("No Offer")            
        
