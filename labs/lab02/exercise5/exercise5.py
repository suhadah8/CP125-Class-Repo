def is_valid_multiple(amount):
    if amount % 10 == 0:
        return True
    else:
        return False

def is_balance_sufficient(amount, balance):
    if balance >= amount:
        return True
    else: 
        return False

def process_withdrawal(amount, balance):
    """
    Processes the withdrawal.
    Returns the new balance if successful.
    Returns "Invalid Amount" if not a multiple of 10.
    Returns "Insufficient Funds" if balance is too low.
    """
    if is_valid_multiple(amount) == False:
        return "Invalid Amount"

    elif is_balance_sufficient(amount, balance) == False:
        return "Insufficient Funds"

    else: 
        new_balance = balance - amount
        return new_balance