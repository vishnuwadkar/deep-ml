def best_slope(xs, ys):
    num = 0
    den = 0

    for i in range(len(xs)):
        num += xs[i]*ys[i]
        den += xs[i]**2
    return num/den
