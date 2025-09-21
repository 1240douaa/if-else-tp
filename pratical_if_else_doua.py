firstName=input("Enter your first name: " )
lastName=input('Enter your last name: ')
if (firstName==""or lastName==""):
    print ("Error:Both first name and last name must be provided.")
else:
    print ("welcome" , firstName , lastName ,"!")
realUsername="admin"
realPassword="password123"
username=input("enter your username: ")
password=input("enter your password: ")
if(username==realUsername)and (password==realPassword):
    print("Login successful.")
elif(username==realUsername)and(password!=realPassword):
    print("Error: Invalid password.")
elif(username!=realUsername)and(password==realPassword):
    
    print("Error: Invalid username.")
else:
    print("Error:Invalid username and password.")