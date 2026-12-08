def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if not a or len(a[0]) != len(b):
        return -1
    
    output = []
    for row in a:
        sum = 0
        for num1, num2 in zip(row, b):
            sum += num1 * num2
        output.append(sum)
    
    return output