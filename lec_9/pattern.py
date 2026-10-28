
def right_triangle_star(rows):
    """Program 1 — Right Triangle Star Pattern

    Explanation:
    - The outer loop runs from 1 to rows.
    - For each value of i, we print '*' once for each row.
    - Example for rows = 5:
      *
      * *
      * * *
      * * * *
      * * * * *
    """
    for i in range(1, rows + 1):
        # Print '*' repeated i times in each row.
        print('* ' * i)


def inverted_triangle(rows):
    """Program 2 — Inverted Triangle

    Here we start from the highest row and go downward.
    So the first line has the most stars, and the last line has one star.
    """
    for i in range(rows, 0, -1):
        # Decreasing row length from rows to 1.
        print('* ' * i)


def number_triangle(rows):
    """Program 3 — Number Triangle

    Each row contains numbers from 1 to the current row number.
    Example:
    1
    1 2
    1 2 3
    """
    for i in range(1, rows + 1):
        # Build a row like 1 2 3 ... i
        print(' '.join(str(j) for j in range(1, i + 1)))


def continuous_number_triangle(rows):
    """Q1. Continuous Number Triangle

    This is same as number triangle but written as a practice pattern.
    """
    for i in range(1, rows + 1):
        # Creates numbers from 1 to i for each row.
        print(' '.join(str(j) for j in range(1, i + 1)))


def inverted_number_triangle(rows):
    """Q2. Inverted Number Triangle

    We print numbers in descending row length.
    """
    for i in range(rows, 0, -1):
        # Row length goes from rows to 1.
        print(' '.join(str(j) for j in range(1, i + 1)))


def right_aligned_triangle(rows):
    """Q3. Right-Aligned Triangle

    We add spaces before stars so the triangle sits to the right side.
    """
    for i in range(1, rows + 1):
        # 'rows - i' spaces move the triangle to the right.
        print(' ' * (rows - i) + '* ' * i)


def floyds_triangle(rows):
    """Floyd's Triangle

    It prints numbers in a sequence, continuing across rows.
    Example:
    1
    2 3
    4 5 6
    7 8 9 10
    """
    number = 1
    for i in range(1, rows + 1):
        for _ in range(i):
            # Print current number and move to the next one.
            print(number, end=' ')
            number += 1
        print()


def hollow_triangle(rows):
    """Q1. Hollow Triangle

    Only the border of the triangle is printed.
    The inside is left empty.
    """
    for i in range(1, rows + 1):
        if i == 1 or i == rows:
            # First and last rows are completely filled.
            print('* ' * i)
        else:
            # For middle rows, print star at start and end only.
            print('*', end=' ')
            print('  ' * (i - 2), end='')
            print('*')


def repeated_number_triangle(rows):
    """Q2. Repeated Number Triangle

    In each row, the row number is repeated that many times.
    Example:
    1
    2 2
    3 3 3
    """
    for i in range(1, rows + 1):
        # str(i) * i repeats the same number i times.
        print(str(i) * i)


def alphabet_triangle(rows):
    """Q3. Alphabet Triangle

    Each row starts from 'A' and keeps increasing.
    Example:
    A
    A B
    A B C
    """
    for i in range(rows):
        # Create letters from A up to the current row length.
        letters = [chr(ord('A') + j) for j in range(i + 1)]
        print(' '.join(letters))


def floyds_triangle_2(rows):
    """Q4. Floyd's Triangle

    This simply calls the earlier Floyd's triangle function.
    """
    floyds_triangle(rows)


def inverted_repeated_number_triangle(rows):
    """Q5. Inverted Repeated Number Triangle

    This is the reverse of repeated_number_triangle.
    Start with the largest row and decrease down to 1.
    """
    for i in range(rows, 0, -1):
        print(str(i) * i)


def binary_triangle(rows):
    """Q6. Binary Triangle

    Each row alternates between 0 and 1.
    Example:
    1
    01
    101
    """
    for i in range(1, rows + 1):
        # For each row, create a string of length i using 0/1 pattern.
        row = ''.join(str(i % 2) for i in range(i))
        print(row)


def right_aligned_number_triangle(rows):
    """Q7. Right-Aligned Number Triangle

    The number triangle is shifted to the right using leading spaces.
    """
    for i in range(1, rows + 1):
        # Move the row right by 'rows - i' spaces.
        print(' ' * (rows - i), end='')
        print(' '.join(str(j) for j in range(1, i + 1)))


def pyramid_star_pattern(rows):
    """Q8. Pyramid Star Pattern

    It is like a centered triangle.
    Spaces are added before the stars to make it look like a pyramid.
    """
    for i in range(1, rows + 1):
        print(' ' * (rows - i) + '* ' * i)


def diamond_pattern(rows):
    """Q9. Diamond Pattern

    First, we print the top half of the diamond, then the bottom half.
    The second loop prints it in reverse order.
    """
    for i in range(1, rows + 1):
        # Top half (increasing row size)
        print(' ' * (rows - i) + '* ' * i)
    for i in range(rows - 1, 0, -1):
        # Bottom half (decreasing row size)
        print(' ' * (rows - i) + '* ' * i)


def multiplication_grid(size):
    """Q10. Multiplication Grid

    This prints a multiplication table in grid form.
    Example: 1x1, 1x2, ..., 5x5
    """
    for i in range(1, size + 1):
        row = []
        for j in range(1, size + 1):
            # Multiply row number with column number and format nicely.
            row.append(str(i * j).rjust(3))
        print(' '.join(row))


# lambda function as a shortcut to create a quick, one-time-use function in Python without giving it a name.

def run_all_patterns():
    """Run all pattern programs together for demonstration.

    This function stores each pattern in a list and executes them one by one.
    """
    programs = [
        ("Program 1 — Right Triangle Star Pattern", lambda: right_triangle_star(5)),
        ("Program 2 — Inverted Triangle", lambda: inverted_triangle(5)),
        ("Program 3 — Number Triangle", lambda: number_triangle(5)),
        ("Q1. Continuous Number Triangle", lambda: continuous_number_triangle(5)),
        ("Q2. Inverted Number Triangle", lambda: inverted_number_triangle(5)),
        ("Q3. Right-Aligned Triangle", lambda: right_aligned_triangle(5)),
        ("Floyd's Triangle", lambda: floyds_triangle(5)),
        ("Q1. Hollow Triangle", lambda: hollow_triangle(5)),
        ("Q2. Repeated Number Triangle", lambda: repeated_number_triangle(5)),
        ("Q3. Alphabet Triangle", lambda: alphabet_triangle(5)),
        ("Q4. Floyd's Triangle", lambda: floyds_triangle_2(5)),
        ("Q5. Inverted Repeated Number Triangle", lambda: inverted_repeated_number_triangle(5)),
        ("Q6. Binary Triangle", lambda: binary_triangle(5)),
        ("Q7. Right-Aligned Number Triangle", lambda: right_aligned_number_triangle(5)),
        ("Q8. Pyramid Star Pattern", lambda: pyramid_star_pattern(5)),
        ("Q9. Diamond Pattern", lambda: diamond_pattern(5)),
        ("Q10. Multiplication Grid", lambda: multiplication_grid(5)),
    ]

    # Loop through each pattern and print its title before running it.
    for title, func in programs:
        print(f"\n{title}")
        func()
        print('-' * 30)


if __name__ == "__main__":
    # When this file is run directly, execute all pattern programs.
    run_all_patterns()


