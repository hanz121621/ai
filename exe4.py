# Exercise 4 - Textbook Price Checker
print("=== Textbook Price Checker ===")

num_books = int(input("How many textbooks do you want to buy? "))

total_cost = 0

for i in range(num_books):
    price = float(input(f"Enter price of book {i+1}: $"))
    total_cost += price

average = total_cost / num_books

print("\nYou want to buy", num_books, "books")
print("Total cost = $", round(total_cost, 2))
print("Average price per book = $", round(average, 2))

if average > 50:
    print("Wow, these books are quite expensive!")
else:
    print("Good prices!")