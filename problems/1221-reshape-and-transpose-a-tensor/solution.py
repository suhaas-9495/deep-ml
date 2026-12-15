import torch

def reshape_transpose(t: torch.Tensor) -> torch.Tensor:
    return t.cpu().reshape(2,3).T
