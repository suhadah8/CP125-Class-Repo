def get_rate_per_kg(destination):
    if destination == "Domestic":
        fee = 5
    else:
        fee = 15
    return fee

def get_express_charge(is_express):
    if is_express == True:
        charge = 10
    else: 
        charge = 0
    return charge

def calculate_shipping_quote(weight, destination, is_express):
    rate = get_rate_per_kg(destination)
    shipping_fee = weight * rate
    express_fee = get_express_charge(is_express)

    total = shipping_fee + express_fee

    return total