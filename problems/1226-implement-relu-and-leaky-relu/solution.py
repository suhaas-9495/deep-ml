import torch

def relu(t: torch.Tensor) -> torch.Tensor:
    return torch.clamp(t, min=0.0)

def leaky_relu(t: torch.Tensor, slope: float = 0.01) -> torch.Tensor:
    return torch.where(t > 0, t, t * slope)