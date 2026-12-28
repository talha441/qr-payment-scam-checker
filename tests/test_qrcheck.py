import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from qrcheck import analyze
class T(unittest.TestCase):
 def test_scam(self):self.assertGreaterEqual(analyze('https://evil.example/verify OTP prize')['score'],60)
 def test_merchant(self):self.assertLess(analyze('bkash merchant pay 01700000000')['score'],60)
if __name__=='__main__':unittest.main()
