import random
name = input("Who are you? > ")
print(f"Hello, {name}!")
heads = 0
tails = 0
print("Tossing a coin...")
for i in range(1, 4):
    result = random.choice(["Heads", "Tails"])
    print(f"Round {i}: {result}")
    if result == "Heads":
        heads += 1
    else:
        tails += 1
print(f"Heads: {heads}, Tails: {tails}")
if heads > tails:
    print(f"{name} won!")
else:
    print(f"{name} lost!")