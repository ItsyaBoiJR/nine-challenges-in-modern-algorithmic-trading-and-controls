import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

# Define a simple trading strategy model using PyTorch
class TradingStrategyModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(TradingStrategyModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)
        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        x = self.softmax(x)
        return x

# Generate dummy market data
def generate_dummy_data(num_samples, input_dim):
    np.random.seed(42)
    X = np.random.randn(num_samples, input_dim).astype(np.float32)
    y = np.random.randint(0, 2, size=(num_samples,)).astype(np.int64)  # Binary classification (Buy/Sell)
    return X, y

# Train the model
def train_model(model, criterion, optimizer, X_train, y_train, epochs=100):
    for epoch in range(epochs):
        # Convert data to PyTorch tensors
        inputs = torch.tensor(X_train)
        labels = torch.tensor(y_train)

        # Forward pass
        outputs = model(inputs)
        loss = criterion(outputs, labels)

        # Backward pass and optimization
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        if (epoch + 1) % 10 == 0:
            print(f'Epoch [{epoch + 1}/{epochs}], Loss: {loss.item():.4f}')

# Test the model
def test_model(model, X_test):
    with torch.no_grad():
        inputs = torch.tensor(X_test)
        outputs = model(inputs)
        predictions = torch.argmax(outputs, axis=1)
    return predictions.numpy()

if __name__ == '__main__':
    # Hyperparameters
    input_dim = 10  # Number of features in the market data
    hidden_dim = 16  # Number of hidden units
    output_dim = 2  # Buy or Sell
    learning_rate = 0.01
    epochs = 50

    # Generate dummy data
    num_samples = 1000
    X, y = generate_dummy_data(num_samples, input_dim)

    # Split data into training and testing sets
    split = int(0.8 * num_samples)
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    # Initialize the model, loss function, and optimizer
    model = TradingStrategyModel(input_dim, hidden_dim, output_dim)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)

    # Train the model
    train_model(model, criterion, optimizer, X_train, y_train, epochs)

    # Test the model
    predictions = test_model(model, X_test)

    # Print results
    print("Predictions:", predictions[:10])
    print("Actual:", y_test[:10])