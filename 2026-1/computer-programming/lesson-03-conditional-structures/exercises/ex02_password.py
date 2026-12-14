# Page 14
# Write a program that checks the validity of a password given by the user.
# If the user types the password '123456', write the message 'Access granted'.
# Otherwise, write 'Access denied';

CORRECT_PASSWORD = "123456"

password = input("Enter the password: ")

print("Access granted" if password == CORRECT_PASSWORD else "Access denied")
