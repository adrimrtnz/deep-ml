def typical(values):
    n = len(values)
    total = sum(values)
    return total / n
    count = dict()
    out = None
    for v in values:
        count[v] = count.get(v, 0) + 1
    if len(set(count.values())) == 1:
        return max(values)
    _max = 0
    for k,v in count.items():
        if v > _max:
            _max = v
            out = k
    return out
