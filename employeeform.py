#employe from

emp_id=int(input("Enter Your Id :"))
emp_name=(input("Enter Your Name :"))
emp_email=(input("Enter Your Email"))
emp_contact=int(input("Enter Your Contact No :"))
emp_address=(input("Enter Your address :"))
emp_department=(input("Enter Your Department :"))
print("Registration Successfuly :")
print("Please Login Here")
user_name=input("Enter Your email :")
if (user_name==emp_email):
    print("Login successfuly")
    print("Your Details :-")
    print("\n",emp_id,"\n",emp_name,"\n",emp_email,"\n",emp_contact,"\n",emp_address,"\n",emp_department)
