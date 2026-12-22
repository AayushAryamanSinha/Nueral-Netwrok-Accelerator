import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.datasets import fetch_openml 

mnist = fetch_openml("mnist_784", version=1, as_frame=False)  

X = mnist.data
y = mnist.target 

X  = X.astype(np.float32) / 255.0


X_train = X[:60000] 
X_test = X[60000:] 

y_train = y[:60000]
y_test = y[60000:]

if __name__ == "__main__":
    print(X_train.shape, X_test.shape)
    plt.imshow(X_train[0].reshape(28, 28), cmap="gray")
    plt.title(f"Actual digit: {y_train[0]}")
    plt.show()
