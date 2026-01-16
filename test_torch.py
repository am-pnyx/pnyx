import torch

def test_torch_import():
    x = torch.tensor([1.0, 2.0])
    assert x.sum().item() == 3.0