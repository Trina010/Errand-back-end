print("Errand to go")
print("Reliable, fast and efficient")
name = input("Please enter your name: ")
errand = input(f"What errand you have for us today {name}: ")
if errand == "market" or errand == "shopping" or errand == "get some things":
    errand_list = input("Give us a list: ")
    cost = input("How much is the total: ")
    print(f"List: {errand_list}")
    print(f"Total: {cost}")
    print("You may proceed.")
elif errand == "waybill":
    transport_waybill = input("Which transport should i use to send out the package: ")
    location_for_waybill = input("Enter the place the package is going to: ")
    number_of_receiver = input("Enter receiver's number: ")
    print(f"Transport Company: {transport_waybill}")
    print(f"Receiver's location: {location_for_waybill}")
    print(f"Phone number of receiver: {number_of_receiver}")
    confirm_details = input("Confirm the receiver's details: ")
    if confirm_details == "yes":
     print("You may proceed.")
    else:
     print("Correct the necessary.")
     print(errand)
elif errand == "delivery":
    delivery_location = input("Where am i taking the package to: ")
    details_receiver_number = input("Phone number of the receiver: ")
    print(f"Location: {delivery_location}")
    print(f"Receiver's number: {details_receiver_number}")
    confirm_details = input("Confirm the receiver's details: ")
    if confirm_details == "yes":
       print("You may proceed.")
    else:
       print("Correct the necessary.")
       print(errand)
else:
    print("You have no errand today.")
    print(errand)
time = input("Okay, how fast would you want us to complete the errand: ")
if time == "fast":
    print("Charges may apply.")
    print("You may proceed.")
elif time == "anytime":
    print("You can proceed.")
else:
    print("Please give us a duration!")
    print(time)
address = input("Please enter your address: ")
phone_number = input("Enter a phone number that we can reach you with: ")
print(f"Name:{name}")
print(f"Errand:{errand}")
print(f"Address:{address}")
print(f"Phone number:{phone_number}")
confirm = input("Confirm your details: ")
if confirm == "yes":
    print("You can proceed with payments")
else:
    print("Please correct the details !")
    print(errand)
print("Disclaimer: Charges may apply.")
errand_complete = True
payment=""