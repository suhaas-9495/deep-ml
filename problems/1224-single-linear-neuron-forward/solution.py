import torch

import torch.nn as nn 

def single_neuron_forward(x: torch.Tensor) -> float:
    layer = nn.Linear(3, 1)
    with torch.no_grad():
        layer.weight.copy_(torch.tensor([[0.5, -0.2, 0.3]]))
        layer.bias.copy_(torch.tensor([0.1]))
        out = layer(x)

    return float(out.item())
    