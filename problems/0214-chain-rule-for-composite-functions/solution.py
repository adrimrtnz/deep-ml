import numpy as np

def _apply_fun(x: float, function: str):
    match function:
        case 'square':
            return 2*x, x**2
        case 'sin':
            return np.cos(x), np.sin(x)
        case 'exp':
            exp = np.exp(x)
            return exp, exp
        case 'log':
            return 1/x, np.log(x)
        case _:
            raise NotImplementedError(f'Function {function} not implemented')


def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    der = 1.0

    for fun in functions[::-1]:
        fun_der, fun_res = _apply_fun(x, fun)
        der *= fun_der
        x = fun_res
    return der




