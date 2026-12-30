import numpy as np

def mse_grad(X, y, weights):
    X = np.atleast_2d(np.asarray(X, dtype=float))
    y = np.atleast_1d(np.asarray(y, dtype=float))
    weights = np.atleast_1d(np.asarray(weights, dtype=float))
    return (2/ y.size) *  X.T @ (X @ weights - y)

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """

    match method:
        case 'batch':
            for _ in range(n_epochs):
                weights = weights - learning_rate * mse_grad(X, y, weights)
        case 'stochastic':
            for _ in range(n_epochs):
                for i in range(len(y)):
                    weights = weights - learning_rate * mse_grad(X[i], y[i], weights)
        case 'mini_batch':
            for _ in range(n_epochs):
                batches = int(np.ceil(len(y) / batch_size))
                for i in range(batches):
                    init = i * batch_size
                    end = (i + 1) * batch_size
                    weights = weights - learning_rate * mse_grad(X[init:end], y[init:end], weights)
        case _:
            raise ValueError('method not  in [batch, stochastic, mini_batch], please provide one of these values')
    return weights
