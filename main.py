# Create a list of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# List comprehensions for even and odd squares
even_squares = [x**2 for x in numbers if x % 2 == 0]
odd_squares = [x**2 for x in numbers if x % 2 != 0]

# Display the results
print("Original List:", numbers)
print("Squares of Even Numbers:", even_squares)
print("Squares of Odd Numbers:", odd_squares)
