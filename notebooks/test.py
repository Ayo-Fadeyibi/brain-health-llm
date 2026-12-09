import torch 
import torch.nn as nn
import torch.optim as optim

device = "cpu"
if torch.accelerator.is_available():
    accelerator = torch.accelerator.current_accelerator()
    if accelerator is not None:
        device = accelerator.type

print(f"Using {device} device")

class LinearRegression(nn.Module):
    def __init__(self, in_features, out_features):
        super().__init__()
        self.linear = nn.Linear(in_features, out_features)  

    def forward(self, x):
        return self.linear(x)

model = LinearRegression(1, 1)
model.to(device)
learning_rate = 0.01
optimizer = optim.Adam(model.parameters(), lr=learning_rate)

loss_fn = nn.MSELoss() #Mean Squared Error Loss

N = 10

D_in = 1
D_out = 1

X = torch.randn(N, D_in, device=device)
true_w = torch.tensor([[2.0]], device=device)
true_b = torch.tensor([1.0], device=device)

y_true = X @ true_w + true_b + 0.1 * torch.randn(N, D_out, device=device)

epsons = 1000

for epson in range(epsons):
    y_hat = model(X)

    loss = loss_fn(y_hat, y_true)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epson % 100 == 0:
        print(f"Epoch {epson}/{epsons}, Loss: {loss.item():.4f}")
        print(f"Predicted weights: {model.linear.weight.data}, Predicted bias: {model.linear.bias.data}")
