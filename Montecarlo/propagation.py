import numpy as np
from collections.abc import Callable

def propagate(rng: np.random.Generator, inputs: list, f: Callable, n: int = 10000):
    """
   If you have a given function (experiment), this will create random values for the fuction.  

    Parameters:

    rng: np.random.Generator - input a seed ex. np.random.default_rng(2)

    inputs: When wanting to use this libary, you can choose between 4 inputs
        - ("constant", Write a value)
        - ("normal", mu, sigma)
        - ("poisson", lambda)
        - ("empirical", array with data)

    f : your function 
    n : amount of simulations

    Returns

    Array with n amount of values calculated with f
    """
    samples = []

    for i in inputs:
        dist_type = i[0]
        params = i[1:]

        if dist_type == "constant":
            sample = np.full(n, params[0])

        elif dist_type == "normal":
            sample = rng.normal(params[0], params[1], n)

        elif dist_type == "poisson":
            sample = rng.poisson(params[0], n)

        elif dist_type == "empirical":
            sample = rng.choice(params[0], size=n, replace=True)

        elif dist_type=="Uniform":
            sample=rng.uniform(params[0],params[1],n)

        samples.append(sample)

    result = f(*samples)

    return result