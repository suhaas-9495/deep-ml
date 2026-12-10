import numpy as np
import math

def chance_yes(score):
    if score >= 0:
        return 1 / (1 + math.exp(-score))  
    else:
        s = math.exp(score)
        return s / (1+s)
