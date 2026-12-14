from math import exp
def sigmoid(xs):
    """Sigmoid of every number in the list xs, each rounded to 4 decimal places.
    You will need `import math` above this function. Replace the line below."""
    ans = []
    for i in xs:
        ans.append(round(1.0 / (1.0 + exp(-i)), 4))
    return ans