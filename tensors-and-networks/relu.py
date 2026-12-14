def relu(xs):
    """ReLU of every number in the list xs. Replace the line below."""
    return [float(i) if i > 0 else 0.0 for i in xs]