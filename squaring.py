def squaring(start, end):
    odd_squares = []
    even_squares = []

    for num in range(start, end + 1):
        square = num ** 2
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)

    print("Odd Squares:", odd_squares)
    print("Even Squares:", even_squares)
squaring(1, 10)