
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

squares = [*2 for n in range(start, end + 1)]

even_squares = [s for s in squares if s % 2 == 0]
odd_squares = [s for s in squares if s % 2 != 0]

print(f"All squares: {squares}")
print(f"Even squares: {even_squares}")
print(f"Odd squares: {odd_squares}")