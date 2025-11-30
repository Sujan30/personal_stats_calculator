from normal_dist import Normal
import unittest


class Testing_Normal_Distributions(unittest.TestCase):
    def __init__(self, methodName = "runTest"):
        self.obj = Normal(0,1)
        super().__init__(methodName)
    def test_expected_val(self):
        print("testing expected val")
        self.assertEqual(self.obj.calculate_expected_value(), 0)
        
    def test_variance(self):
        print("testing variance")
        self.assertEqual(self.obj.calculate_variance(),1)

    
        
        

if __name__ == "__main__":
    unittest.main()