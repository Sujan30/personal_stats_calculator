
class Distribution:
    def expected_value(self):
        return NotImplementedError  
    def calculate_variance(self):
        return NotImplementedError
    def calculate_pmf(self):
        return NotImplementedError
    def calculate_pdf(self, x):
        return NotImplementedError
    def calculate_cdf(self, x):
        return NotImplementedError
    def sample(self, n=1):
        return NotImplementedError