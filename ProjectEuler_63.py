# How many n-digit numbers exist that are also an n-th power?
# Feels like for low numbers there are going to be a lot...

def is_n_digits_and_nth_power(x: int, n:int) -> bool:
    return len(str(x**n)) == n

test_input = range(1, 100)
test_powers = range(1, 100)
results = []

for input in test_input:
    for power in test_powers:
        if is_n_digits_and_nth_power(input, power):
            print(input, power, input**power)
            results.append(input**power)
# So we seem to tap out at 9 as an input
# Why must this be true?
# 10^2 is already 3 digits, 10^3 is already 4 digits
# It follows that for any input >= 10, the digits will always be too big
# Why the cap at 9^21?
# Well 9^22 is 984770902183611232881, still 21 digits long
# It follows that any power above that can grow in length by at most one digit each time
# So now it's fallen behind once, it will stay behind forever

print(len(results))
