#Chapter 1 Exercises
#Part 1
print(round(42.5))
print(round(43.5))

#Python seems to round numbers to the nearest even integer, I assume it is used to reduce errors.

#Part 2
print(+2)
#The result is written as 2.
print(2++2)
#The result is 4 and there is no error but the line appears as red in my software.
print(4 2)
#I received a syntax error.
print42.5
print(42.5
#When I leave out both parentheses, it gives me a syntax error
#When I leave out a parentheses, it says "(" was never closed.

#Part 3
765
2.718
'2 pi'
abs(-7)
abs(-7.0)
abs
int
type

#Guesses
int
float
string
int
float
function
type
function

#Results
print(type(765))
print(type(2.718))
print(type('2 pi'))
print(type(abs(-7)))
print(type(abs(-7.0)))
print(type(abs))
print(type(int))
print(type(type))

#Part 4
print("-"*80)
sec_in_min = 42 * 60 + 42
mile_in_10k = 10 / 1.61
sec_per_mile = sec_in_min / mile_in_10k
min_per_mile = sec_per_mile / 60
min_per_mile_int_only = sec_per_mile // 60
mile_per_hour = (6.211180124223602 / (2562 / 3600)) # Here we re-use values from the previous calculations.
print(f"""1. {sec_in_min} Seconds in Min.
2. {mile_in_10k} Miles in 10K.
3. {sec_per_mile} Seconds per Mile.
4. {min_per_mile} Minutes per Mile.
   {min_per_mile_int_only} Minutes per Mile, integer part only.
5. {mile_per_hour} Miles per hour.
""")

#Chapter 2 Exercises
#Part 1

from math import pi, cos, sin, e, pow, exp
radius = 5
volume = (4/3)*pi*radius**3
print(f"The volume of a sphere with radius {radius} centimeters is: {volume.3f} centimeters^3.")

#Part 2
x = 42
pythagorean_identity = cos(x)**2 + sin(y)**2
print(f"""Is the Pythagorean identity true for {x}?
{"Yes" if pythagorean_identity == 1 else "No"} the Pythagorean identity was {pythagorean_identity}""")

#Part 3
euler_number_squared = e**2
print(f"Euler's Number Squared via the exponentiation operator: {euler_number_squared:>.32f}")
euler_number_squared = pow(e,2)
print(f"Euler's Number Squared via math.pow: {euler_number_squared:>53.32f}")
euler_number_squared = exp(2)
print(f"Euler's Number Squared via math.exp: {euler_number_squared:>53.32f}")

#I feel like a lot of the GitHub solutions were better but it was fun trying my own. I feel like mine could definitely be improved through more practice.