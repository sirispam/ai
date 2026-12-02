task = "Classify: The phone is good but costly."

zero = task + "\nAnswer Positive, Negative or Mixed."

one = "Good product: Positive\n" + task

few = """Good product: Positive
Worst product: Negative
Good but expensive: Mixed
""" + task

cot = task + "\nList positive and negative points, then classify."

role = "You are a sentiment analyst.\n" + task

print("Zero-shot:\n", zero)

print("\nOne-shot:\n", one)

print("\nFew-shot:\n", few)

print("\nChain-of-thought:\n", cot)

print("\nRole-based:\n", role)