#   Samuel Harrison
#   3042384
#   1/24/2023

#   this code inside of main proves all of the listed questions with list comprehensions
#   ∀ variable related to all while ∃ relates to any
def main():

    print('question 1a')
    #   a list comprehension using range 0-10 as variable x
    #   if any variable is less than 2, it prints True, else False
    print(True if [True for x in range(11) if x < 2] else False)

    print('question 1b')
    #   a list comprehension using range 0-10 as variable x
    #   if all variables are less than 2, it prints True, else False
    print(True if all([x < 2 for x in range(11)]) else False)

    print('question 1c')
    #   a list comprehension using range 0-10 as variable x
    #   if any variable is less than 2 or greater than 7, it prints True, else False
    print(True if [True for x in range(11) if x < 2 or x > 7] else False)

    print('question 1d')
    #   a list comprehension using range 0-10 as variable x
    #   if all variables are less than 2 or greater than 7, it prints True, else False
    print(True if all([x < 2 or x > 7 for x in range(11)]) else False)

    print('question 1e')
    #   a list comprehension using range 0-10 as variable x
    #   if any x is less than 5, it prints True, proving De Morgan's Law for Existential Quantifiers, else False
    print(True if [True for x in range(11) if x < 5] else False)

    print('question 1f')
    #   a list comprehension using range 0-10 as variable x
    #   if all x are less than 5, it prints True, proving De Morgan's Law for Universal Quantifiers, else False
    print(True if all([x < 5 for x in range(11)]) else False)

    print('question 2a')
    #   a nested list comprehension using listed variables with x and y
    #   if all multiplications of x and y equal 1, True, else False
    print(True if all([x*y == 1 for x in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1} for y in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1}]) else False)

    print('question 2b')
    #   a nested for loop using variables x and y
    #   if any x makes all x*y = 1, True, else False
    print(True if all(x * y == 1 for y in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1} for x in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1}) else False)

    print('question 2c')
    #   a nested for loop using variables x and y
    #   if any y makes all x*y = 1, True, else False
    print(True if all(x * y == 1 for x in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1} for y in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1}) else False)

    print('question 2d')
    #   a nested for loop using variables x and y
    #   if any y makes all x*y = 1, True, else False
    print(True if all(x * y == 1 for x in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1} for y in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1}) else False)

    print('question 2e')
    #   a nested for loop using variables x and y
    #   if any x makes all x*y = 1, True, else False
    print(True if all(x * y == 1 for y in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1} for x in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1}) else False)

    print('question 2f')
    #   a nested for loop using variables x and y
    #   if any x makes any x*y = 1, True, else False
    print(True if any(x * y == 1 for y in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1} for x in {1, 2, 4, 5, 10, 0.5, 0.25, 0.2, 0.1}) else False)

#   runs main
if __name__ == '__main__':
    main()

