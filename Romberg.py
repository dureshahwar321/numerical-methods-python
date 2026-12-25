from math import exp


# Algorithm 4.2. Romberg integration
# Input: function f, endpoints a and b, and number of rows n > 0.
# Output: print each Romberg row and return the final estimate.
def romberg(f, a, b, n):
    if n < 1:
        raise ValueError("n must be at least 1")

    R = [[], [0.0] * (n + 1), [0.0] * (n + 1)]

    # Step 1. Compute the first trapezoidal approximation.
    h = b - a
    R[1][1] = (h / 2) * (f(a) + f(b))

    # Step 2. Print the first row.
    print(f"Row 1: {R[1][1]:.12f}")

    # Step 3. For i = 2, ..., n, carry out Steps 4 through 8.
    for i in range(2, n + 1):

        # Step 4. Compute R[2][1] using the new midpoints.
        total = 0
        for k in range(1, 2**(i - 2) + 1):
            x = a + (k - 0.5) * h
            total += f(x)

        R[2][1] = (R[1][1] + h * total) / 2

        # Step 5. Compute columns j = 2, ..., i by extrapolation.
        for j in range(2, i + 1):
            R[2][j] = R[2][j - 1] + (
                (R[2][j - 1] - R[1][j - 1]) / (4**(j - 1) - 1)
            )

        # Step 6. Print the i entries of the current row.
        print(f"Row {i}:", end=" ")
        for j in range(1, i + 1):
            print(f"{R[2][j]:.12f}", end="  ")
        print()

        # Step 7. Halve the step size.
        h = h / 2

        # Step 8. Copy the current row into the previous row.
        for j in range(1, i + 1):
            R[1][j] = R[2][j]

    # Step 9. Stop and return the last entry.
    return R[1][n]


# Example: integrate e^x from 0 to 1 using 6 rows.
answer = romberg(exp, 0, 1, 6)
print(f"Integral = {answer:.12f}")