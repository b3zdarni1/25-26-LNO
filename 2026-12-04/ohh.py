I = [
    [10, 50, 100],
    [250, 255, 150],
    [100, 100, 100],
]

m, n = 3, 3
x, y = 4, 4
J = []

for u in range(x):
    r = (u + 0.5) * m / x - 0.5
    r = max(0, min(r, m - 1))
    i = int(r)
    i1 = min(i + 1, m - 1)
    a = r - i

    row = []
    for v in range(y):
        c = (v + 0.5) * n / y - 0.5
        c = max(0, min(c, n - 1))
        j = int(c)
        j1 = min(j + 1, n - 1)
        b = c - j

        q0 = (1 - a) * I[i][j] + a * I[i1][j]
        q1 = (1 - a) * I[i][j1] + a * I[i1][j1]
        row.append(round((1 - b) * q0 + b * q1))

    J.append(row)

for row in J:
    print(*row)