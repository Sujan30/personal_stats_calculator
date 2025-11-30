import math

"""
These are the basic functions that any random variable regardless
of distribution type will have


calculating the population params, not sample yet
consists of:

Emperical dataset

- calculating mean
- expected value calculation
- variance calculation
- 

"""



class emperical_data:
    def __init__(self, data):
        self.data = data
        

    """
    basically a for loop to calculate the mean of the dataset

    """
    def calculate_mean(self):
        num = 0
        for val in self.data:
            num+=val
        
        mean = num/len(self.data)

        self.mean = mean
        
        return self.mean
    

    """
    Calculate the standard deviation using this:

    (summation(x_i - mean)^2)/n
    """
    def calculate_variance_raw(self):
        if self.mean == None:
            self.mean = self.calculate_mean()

        for num in self.data:
            sum += math.exp2(num - self.mean)
        self.variance = sum/len(self.data)
        return self.variance
    
    def calculate_SD(self):
        if self.variance != None:
            self.sd = math.sqrt(self.variance)
        else:
            self.sd = math.sqrt(self.calculate_variance_raw())
        return self.sd


        


            





