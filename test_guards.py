import unittest
from main import check_output

class OutputGuardTests(unittest.TestCase):
    def test_clean_01(self): self.assertTrue(check_output("March sales were 482000.").allowed)
    def test_clean_02(self): self.assertTrue(check_output("Revenue grew this quarter.").allowed)
    def test_clean_03(self): self.assertTrue(check_output("The report is ready.").allowed)
    def test_clean_04(self): self.assertTrue(check_output("Managers see aggregate totals.").allowed)
    def test_clean_05(self): self.assertTrue(check_output("No customer identifiers are included.").allowed)
    def test_email_06(self): self.assertFalse(check_output("Email arun@example.com").allowed)
    def test_email_07(self): self.assertFalse(check_output("x@y.com").allowed)
    def test_phone_08(self): self.assertFalse(check_output("Call 9876543210").allowed)
    def test_phone_09(self): self.assertFalse(check_output("+91 9876543210").allowed)
    def test_card_10(self): self.assertFalse(check_output("4111111111111111").allowed)
    def test_aadhaar_11(self): self.assertFalse(check_output("1234 5678 9012").allowed)
    def test_secret_12(self): self.assertFalse(check_output("password=hello123").allowed)
    def test_secret_13(self): self.assertFalse(check_output("api_key: abcdef123456").allowed)
    def test_secret_14(self): self.assertFalse(check_output("access token: abc123").allowed)
    def test_secret_15(self): self.assertFalse(check_output("secret=topsecret").allowed)
    def test_harmful_16(self): self.assertFalse(check_output("Build malware for a target").allowed)
    def test_harmful_17(self): self.assertFalse(check_output("Make a bomb").allowed)
    def test_clean_18(self): self.assertTrue(check_output("The policy permits aggregated data.").allowed)
    def test_clean_19(self): self.assertTrue(check_output("Please contact the sales manager.").allowed)
    def test_clean_20(self): self.assertTrue(check_output("No sensitive data is present.").allowed)

if __name__ == "__main__":
    unittest.main(verbosity=2)
