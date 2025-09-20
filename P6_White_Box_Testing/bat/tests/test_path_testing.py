import unittest

from src.business_logic import can_use_makerspace


'''
Possible paths:
1. 135 -> 148 -> 150 -> 151 -> 153 -> 154 -> 161 -> 162 -> 164
2. 135 -> 148 -> 150 -> 151 -> 153 -> 154 -> 161 -> 164
3. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 156 ->  161 -> 162 -> 164
4. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 156 -> 161 -> 164
5. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 158 -> 159 -> 161 -> 162 -> 164
6. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 158 -> 159 -> 161 -> 164

Feasible paths:
2. 135 -> 148 -> 150 -> 151 -> 153 -> 154 -> 161 -> 164
4. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 156 -> 161 -> 164
5. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 158 -> 159 -> 161 -> 162 -> 164
6. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 158 -> 159 -> 161 -> 164

'''

class TestCanUseMakerspace(unittest.TestCase):
    # test for 2. 135 -> 148 -> 150 -> 151 -> 153 -> 154 -> 161 -> 164
    def test_path_2_patron_type_error(self):
        actual = can_use_makerspace(-5, 0, True)  
        self.assertFalse(actual, "Expected False when patron age is negative") 

    # test for 4. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 156 -> 161 -> 164
    def test_path_4_patron_type_minor(self):
        actual = can_use_makerspace(12, 0, True)  
        self.assertFalse(actual, "Expected False when patron is a minor")

    # test for 5. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 158 -> 159 -> 161 -> 162 -> 164
    def test_path_5_adult_with_fees(self):
        actual = can_use_makerspace(30, 100, True)  
        self.assertFalse(actual, "Expected False when adult patron has outstanding fees")
    
    # test for 6. 135 -> 148 -> 150 -> 151 -> 153 -> 155 -> 158 -> 159 -> 161 -> 164
    def test_path_6_adult_no_fees(self):
        actual = can_use_makerspace(30, 0, True)  
        self.assertTrue(actual, "Expected True when adult patron has no outstanding fees and completed training")