import numpy as pandas
def scores(movies, taste):
    result = []
    for movie in movies:
        score = 0
        for i in range(len(taste)):
            score = score + movie[i]*taste[i]
        result.append(score)
    return result
