p = float(input("What is the price of the bill? ").strip().removeprefix("$"))
t = float(input("What is the tip percentage? ").strip().removesuffix("%")) / 100
n = int(input("How many people? "))

total = (p * (1 + t)) / n
print(f"Each person pays: ${total:.2f}")
