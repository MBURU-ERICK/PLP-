usd = float(input("Enter an amount in US Dollars: "))
rate = 129.38   # 1 USD = 129.38 KSH

converted = usd * rate
print(f"{usd:.2f} USD is {converted:.2f} in Kenyan shilling .")
