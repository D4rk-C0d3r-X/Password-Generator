import random
import string

print("--- D4rk-C0d3r-X Password Generator ---")
length = int(input("Password ki length kitni chahiye?: "))

chars = string.ascii_letters + string.digits + string.punctuation
password = "".join(random.choice(chars) for i in range(length))

print(f"Tera naya password ye raha: {password}")
