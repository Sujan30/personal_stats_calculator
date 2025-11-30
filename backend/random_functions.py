from distributions import Distribution
from scipy.integrate import quad


class Random_functions():
    def __init__(self, function, lower, upper):
        self.function = function
        self.lower = lower
        self.upper = upper
    
    def calculate_expected_value(self, function = None):
        """
        Definite integral of PMF 
        """
        #this will calculate the expected value (the mean)
        self.mu = quad(self.function,self.lower, self.upper)
        self.expected_value = self.mu
        return self.expected_value
    
    def calculate_variance_hard(self):
        """

        Formula to use:

        E(x^2) - E(x)^2
        
        """
        self.e_x2 = quad(lambda x: (x**2) * self.function, self.lower, self.upper)
        self.calculate_expected_value(self, self.e_x2)

        if self.expected_value == None:
            self.expected_value = self.calculate_expected_value()

        self.variance = self.e_x2 - (self.expected_value**2)
        return self.variance
