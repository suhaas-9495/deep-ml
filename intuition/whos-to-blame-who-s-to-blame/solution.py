def effect(paths):
    t_e = 0.0;
    for path in paths:
        pp = 1.0

        for rate in path:
            pp = rate * pp

        t_e = t_e + pp

    return t_e

