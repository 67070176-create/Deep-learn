def dense(x, W, b):
    """One fully connected layer, before its activation: W x + b.

    x is a list of numbers, W a list of rows (one row per neuron), b a list
    with one bias per neuron. Round each output to 4 decimal places.
    Replace the line below."""
    ans = []
    for j in range(len(W)):
        total = b[j]
        for i in range(len(x)):
            total += W[j][i] * x[i]
        ans.append(round(float(total), 4))
    return ans
