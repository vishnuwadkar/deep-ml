def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    rows = len(a[0])
    cols = len(b)
    if rows == cols:
        res = []
        for row in a:
            score = 0
            for i in range(cols):
                score += row[i]*b[i]
            res.append(score)
        return res
    else:
        return(-1)
