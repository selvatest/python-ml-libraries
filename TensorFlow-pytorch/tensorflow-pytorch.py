import torch
import torch.nn as nn

model = nn.Linear(3, 1)  # example: 3 inputs, 1 output
x = torch.tensor([[2.0, 4.0, 6.0]])
y = model(x)
print(y)