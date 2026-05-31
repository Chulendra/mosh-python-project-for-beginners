SUPPORTED_CURRENCIES = ('USD', 'EUR', 'CAD')
ratios = (1, 2, 3)

def prompt_user(prompt, prompt_type):
    while True:
        user_input = input(prompt).upper()

        if prompt_type == "amount":
            try:
                amount = float(user_input)
                assert amount > 0
                return amount
            except ValueError, AssertionError:
                print(f"Invalid {prompt_type}")

        elif prompt_type == "currency":
            try:
                assert user_input in SUPPORTED_CURRENCIES
                return user_input
            except AssertionError:
                print(f"Invalid {prompt_type}")

if __name__ == '__main__':
    amount = prompt_user("Enter the amount: ", "amount")
    source_currency = prompt_user(f"Source currency: ({'/'.join(SUPPORTED_CURRENCIES)}): ", "currency")
    target_currency = prompt_user(f"Target currency: ({'/'.join(SUPPORTED_CURRENCIES)}): ", "currency")

    if source_currency == target_currency:
        print("Currencies match!")

    else:
        source_index = SUPPORTED_CURRENCIES.index(source_currency)
        target_index = SUPPORTED_CURRENCIES.index(target_currency)

        source_ratio = ratios[source_index]
        target_ratio = ratios[target_index]

        target_amount = amount * (target_ratio / source_ratio)
        print(f"{amount} {source_currency} is equal to {target_amount} {target_currency}")

