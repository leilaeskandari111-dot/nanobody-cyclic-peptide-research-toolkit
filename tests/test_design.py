import unittest
from ncp_design.design.cyclic_peptide import make_cyclic_candidate
from ncp_design.structure.contacts import classify_contact

class TestToolkit(unittest.TestCase):
    def test_candidate(self):
        self.assertEqual(make_cyclic_candidate("ABC", "GG"), "ABCGG")
    def test_salt_bridge(self):
        self.assertEqual(classify_contact("ARG", "ASP", 3.0), "possible salt bridge")

if __name__ == "__main__":
    unittest.main()
