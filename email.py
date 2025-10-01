class InvalidEmailError(Exception):
    pass
def validate_email(prompt):
     while True:    
        try:
            mail_user= input("enter your mail")
            if mail_user == "":
                raise ValueError("mail can not be empty")
            if "@" not in mail_user:
                raise InvalidEmailError("email must have @")
            user, domain = mail_user.split("@")
            if "." not in domain:
                raise InvalidEmailError("Email must have '.' after @")
            return mail_user

        except ValueError as e:
            print(e)
        except InvalidEmailError as e:
            print("Invalid email:", e)
          
email = validate_email("Enter your email: ")
print(f"Email accepted: {email}")
print()