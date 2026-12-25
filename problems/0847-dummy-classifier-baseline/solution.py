from collections import Counter
import math

def dummy_classifier(y_train, n_test, strategy, constant=None):

    counts = Counter(y_train)
    classes = sorted(counts.keys())

    if strategy == "most_frequent":
        most_common = max(classes, key=lambda c: counts[c])
        return [most_common] * n_test

    elif strategy == "constant":
        return [constant] * n_test

    elif strategy == "uniform":
        k = len(classes)
        return [classes[i % k] for i in range(n_test)]

    elif strategy == "stratified":
        total = len(y_train)

        allocations = {}

        for c in classes:
            frequency = counts[c] / total
            exact_count = n_test * frequency
            allocations[c] = math.floor(exact_count)

        remaining = n_test - sum(allocations.values())

        fractions = {
            c: (n_test * counts[c] / total) - allocations[c]
            for c in classes
        }

        priority = sorted(classes, key=lambda c: (-fractions[c], c))

        for c in priority[:remaining]:
            allocations[c] += 1

        predictions = []

        for c in classes:
            predictions.extend([c] * allocations[c])

        return predictions

    else:
        raise ValueError("Invalid strategy")