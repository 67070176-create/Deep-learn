def one_hot(labels, num_classes):
    """One row per label: num_classes floats, 1.0 in the position of the label
    and 0.0 everywhere else. Replace the line below."""
    ans = []
    for i in labels:
        row = [0.0] * num_classes
        row[i] = float(1)
        ans.append(row)
    return ans
