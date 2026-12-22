import numpy as np


class NeuralNetwork:

    def __init__(self, input_size, hidden1, hidden2, output_size):

        rng = np.random.default_rng(42)

        self.W1 = rng.standard_normal(
            (hidden1, input_size), dtype=np.float32
        )
        self.W1 *= np.sqrt(2 / input_size)

        self.b1 = np.zeros((hidden1, 1), dtype=np.float32)

        self.W2 = rng.standard_normal(
            (hidden2, hidden1), dtype=np.float32
        )
        self.W2 *= np.sqrt(2 / hidden1)

        self.b2 = np.zeros((hidden2, 1), dtype=np.float32)

        self.W3 = rng.standard_normal(
            (output_size, hidden2), dtype=np.float32
        )
        self.W3 *= np.sqrt(1 / hidden2)

        self.b3 = np.zeros((output_size, 1), dtype=np.float32)


    def relu(self, Z):
        return np.maximum(0, Z)


    def forward(self, X):

        self.Z1 = self.W1 @ X + self.b1
        self.A1 = self.relu(self.Z1)

        self.Z2 = self.W2 @ self.A1 + self.b2
        self.A2 = self.relu(self.Z2)

        self.Z3 = self.W3 @ self.A2 + self.b3
        self.A3 = self.softmax(self.Z3)

        return self.A3

    
    def softmax(self, Z):
        Z = Z - np.max(Z, axis=0, keepdims=True)

        exp_Z = np.exp(Z)

        return exp_Z / np.sum(exp_Z, axis=0, keepdims=True)  
    

    def cross_entropy(self, prediction, y): 

        m = prediction.shape[1] 

        correct_probs = prediction[y, np.arange(m)] 

        correct_probs = np.clip(correct_probs, 1e-12, 1.0) 

        loss = -np.mean(np.log(correct_probs)) 

        return loss 
    

    def backward(self, X, y):

        m = X.shape[1]


        dZ3 = self.A3.copy()
        dZ3[y, np.arange(m)] -= 1
        dZ3 /= m

        self.dW3 = dZ3 @ self.A2.T
        self.db3 = np.sum(dZ3, axis=1, keepdims=True)


        dZ2 = (self.W3.T @ dZ3) * (self.Z2 > 0)

        self.dW2 = dZ2 @ self.A1.T
        self.db2 = np.sum(dZ2, axis=1, keepdims=True)


        dZ1 = (self.W2.T @ dZ2) * (self.Z1 > 0)

        self.dW1 = dZ1 @ X.T
        self.db1 = np.sum(dZ1, axis=1, keepdims=True) 

    def update_weights(self, learning_rate):

        self.W1 -= learning_rate * self.dW1
        self.b1 -= learning_rate * self.db1

        self.W2 -= learning_rate * self.dW2
        self.b2 -= learning_rate * self.db2

        self.W3 -= learning_rate * self.dW3
        self.b3 -= learning_rate * self.db3




if __name__ == "__main__":

    from Software.dataset import X_train, y_train

    model = NeuralNetwork(784, 128, 64, 10)

    X = X_train[0:1].T
    y = y_train[0:1]

    output = model.forward(X)

    loss = model.cross_entropy(output, y)

    print("Probabilities:")
    print(output)

    print("Predicted digit:", np.argmax(output))
    print("Actual digit:", y[0])
    print("Loss:", loss)