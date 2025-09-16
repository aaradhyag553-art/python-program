#14. A user enters a password. Check if the password length is at least 8 characters. If yes, print "Strong", otherwise "Weak".
# Take password input
password = input("Enter your password: ")

# Check length
if len(password) >= 8:
    print("Strong")
else:
    print("Weak")
