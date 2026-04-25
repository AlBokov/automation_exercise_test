
def price_product(price_product: str):
    num = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

    price = ''

    for i in price_product:
        if i in num:
            price += i

    return price