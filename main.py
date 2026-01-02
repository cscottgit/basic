import numpy as np
import time

# Sigmoid activation function
# new description
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Derivative of the sigmoid functiontime
def sigmoid_derivative(x):
    return x * (1 - x)


class NeuralNetwork:
    def __init__(self, layer_sizes, learning_rate=0.1):
        # Initialize weights and biases for each layer
        self.weights = [np.random.uniform(size=(layer_sizes[i], layer_sizes[i+1])) for i in range(len(layer_sizes)-1)]
        self.biases = [np.zeros((1, layer_sizes[i+1])) for i in range(len(layer_sizes)-1)]
        self.learning_rate = learning_rate
        self.activations = []

    def feedforward(self, inputs):
        self.activations = [inputs]
        activation = inputs
        
        # Calculate activation for each layer
        for weights, bias in zip(self.weights, self.biases):
            net_inputs = np.dot(activation, weights) + bias
            activation = sigmoid(net_inputs)
            self.activations.append(activation)
        
        return activation

    def backpropagate(self, expected_output):
        # Start with the output layer error
        error = expected_output - self.activations[-1]
        delta = error * sigmoid_derivative(self.activations[-1])
        
        # Backpropagate the error
        for i in range(len(self.weights) - 1, -1, -1):
            # Calculate weight and bias updates
            d_weights = self.activations[i].T.dot(delta)
            d_bias = np.sum(delta, axis=0, keepdims=True)
            
            # Update weights and biases
            self.weights[i] += d_weights * self.learning_rate
            self.biases[i] += d_bias * self.learning_rate
            
            # Calculate the error for the previous layer
            if i > 0:
                error = delta.dot(self.weights[i].T)
                delta = error * sigmoid_derivative(self.activations[i])

    def train(self, inputs, expected_outputs, epochs):
        for _ in range(epochs):
            self.feedforward(inputs)
            self.backpropagate(expected_outputs)

if __name__ == '__main__':
    start_time = time.time()

    # Example: XOR problem
    # Input dataset
    X = np.array([[0,0], [0,1], [1,0], [1,1]])
    # Output dataset            
    y = np.array([[0], [1], [1], [0]])
    
    # Define network architecture: 2 inputs, two hidden layers with 4 and 3 nodes, 1 output
    nn = NeuralNetwork([2, 4, 4, 4, 1])
    
    # Train the neural network
    nn.train(X, y, 300000)
        # Test the neural network
    print("Predictions after training:")
    for i in range(len(X)):
        prediction = nn.feedforward(X[i])
        print(f"Input: {X[i]} -> Predicted: {prediction[0]} (Expected: {y[i][0]})")

    end_time = time.time()
    execution_time = end_time - start_time
    print(f"\nScript finished in {execution_time:.2f} seconds.")
    






