import numpy as np 

def gpt_feedforward(
    x: np.ndarray,
    w1: np.ndarray,
    b1: np.ndarray,
    w2: np.ndarray,
    b2: np.ndarray) -> np.ndarray:
    h = x @ w1 + b1
    a = 0.5 * h * (1.0 + np.tanh (np.sqrt(2.0 / np.pi) * (h + 0.044715 * (h **3))))
    return a @ w2 + b2