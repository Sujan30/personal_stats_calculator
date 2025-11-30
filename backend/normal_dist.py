import math
from distributions import Distribution
import numpy as np
from scipy.integrate import quad


"""

calculating methods for normal dist:

- expected value == mean


"""


class Normal(Distribution):
    def __init__(self, mu, sd):
        self.mu = mu
        self.sd = sd
    
    def calculate_expected_value(self):
        """
        Using the mu variable
        """
        self.expected_value = self.mu
        return self.expected_value
    
    def calculate_variance(self):
        """
        Using the variables
        """
        self.variance = self.sd**2
        return self.variance
    
    def pdf_function(self, x):
        """
        this is the pdf function for a normal distribution

        the formula:

        (1/(sqrt(2pi)*SD)) ^ (-((x-mean)^2)/(2*SD^2))

        """

        return math.pow(1/(math.sqrt(2*math.pi())*self.sd), -1*(((x-self.mu)**2)/(2*(self.sd**2))))

    def cdf_function(self, lower, upper):
        integrate = quad(self.pdf_function, lower, upper)
        return integrate

    def calculate_cdf(self, lower=None,  upper=None):
        """
        calculate the pdf using the formula

        such as P(x<X), P(x >= X)

        here we need to check preconditions for lower and upper

        ex:
        P(x>2) means lower is 2, and upper is set to infinity
        P(x<2) means upper is 2, and lower is set to neg inf.
        P(a<x<b) is easy because a is lower, b is upper
        """

        if lower is None and upper is not None:
            self.cdf_function(lower=-math.inf, upper=upper)
        
        if lower is not None and upper is None:
            self.cdf_function(lower, math.inf)
        
        if lower is not None and upper is not None:
            self.cdf_function(lower, upper)
        
        else:
            raise ValueError("need to provide atleast an upper or lower, both are blank rn")
        



    def calculate_pdf(self, value):
        """
        the height of the curve
        """
        return self.pdf_function(value)
    
    



    
    
        
    
        
