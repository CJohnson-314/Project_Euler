# Find the smallest positive integer x
# Such that x, 2x, 3x, 4x, 5x, 6x all have the same digits

# Initial observations:
	# x must be at least 6 digits long
	# x must start with a 1

def multiple_has_same_digits(x:int, multiple:int) -> bool:
    if sorted(str(x)) == sorted(str(x * multiple)):
        return True
    else:
        return False

x = 100000
while x <= 300000:
    results = []
    for n in range(2,7):
        results.append(multiple_has_same_digits(x, n))
    if all(results):
        print(x, 2*x, 3*x, 4*x, 5*x, 6*x)
    x += 1
