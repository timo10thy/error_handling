class InsufficientFundsError(Exception):
    pass
class  InvalidTransactionError(Exception):
    pass

def process_withdrawal(prompt, balance, min_balance):
    while True:
        try:
            user_withdrawal = float(input("amount: "))
           
            if  user_withdrawal <= 0:
                raise InvalidTransactionError("Amount must be greater than zero.")
            new_balance = balance - user_withdrawal
            if new_balance < min_balance:
                raise InsufficientFundsError("Insufficient funds. Cannot go below minimum balance.")
            return user_withdrawal
        except ValueError:
            print("Invalid input. Please enter a number.")
        except InvalidTransactionError as e:
            print("Invalid transaction:", e)
        except InsufficientFundsError as e:
            print("Transaction error:", e)
amount = process_withdrawal("Enter withdrawal amount: $", 1000.00, 100.00)
print(f"Withdrawal successful: ${amount}")
print(f"New balance: ${1000.00 - amount}")
print()
