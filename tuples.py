numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
doubled = [x * 2 for x in numbers]
print("Doubled:", doubled)

evens = [x for x in numbers if x % 2 == 0]
print("Evens:", evens)

odd_squares = [x**2 for x in numbers if x % 2 != 0]
print("Odd Squares:", odd_squares)

words = ["apple", "bat", "cat", "dragon"]

upper_words = [w.upper() for w in words]
print("Uppercase:", upper_words)

long_words = [w for w in words if len(w) > 3]
print("Long Words:", long_words)