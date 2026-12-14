def match(taste, movie):
    return sum(x*y for x,y in zip(taste, movie))
