shopping_cart = []
i = 1

print("Enter five shopping items:")
while i <= 5:
    item = input(f"{i}. ")
    shopping_cart.append(item)
    i = i + 1

new_item = input("\nEnter an item to insert: ")
position = int(input("Enter the position: "))
shopping_cart.insert(position, new_item)
print("Cart after insert():", shopping_cart)

extra_items = [input("\nEnter additional item 1: "), input("Enter additional item 2: ")]
shopping_cart.extend(extra_items)
print("Cart after extend():", shopping_cart)

name = input("\nEnter an item to remove: ")
shopping_cart.remove(name)
print("After remove():", shopping_cart)

index = int(input("Enter index to delete: "))
del shopping_cart[index]
print("After del:", shopping_cart)

last = shopping_cart.pop()
print("Popped last item:", last)
print("After pop():", shopping_cart)

index = int(input("Enter index to pop: "))
popped = shopping_cart.pop(index)
print(f"Popped item at index {index} is {popped}")
print("After pop(index):", shopping_cart)

print("\nTotal items:", len(shopping_cart))
print("Maximum item:", max(shopping_cart))
print("Minimum item:", min(shopping_cart))
print("Sorted list:", sorted(shopping_cart))

shopping_cart.sort()
print("Cart after sort():", shopping_cart)

prices = [50, 45, 58, 50]
print("Sum of prices: Rs.", sum(prices))

print("\nFinal shopping cart:", shopping_cart)