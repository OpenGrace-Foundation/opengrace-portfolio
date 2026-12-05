"""Portfolio example: static subset validation, NOT authorization enforcement."""
import unittest

def subset_errors(parent, child):
    errors = []
    for key in ("actions", "resources", "read_paths", "write_paths"):
        if not set(child.get(key, ())).issubset(parent.get(key, ())):
            errors.append(key)
    if child.get("budget_minor", 0) > parent.get("budget_minor", 0):
        errors.append("budget_minor")
    if child.get("may_delegate", False) and not parent.get("may_delegate", False):
        errors.append("may_delegate")
    return errors

class DelegationExampleTests(unittest.TestCase):
    def setUp(self):
        self.parent = {"actions": ["READ_REPO", "WRITE_CODE"], "resources": ["sandbox"],
                       "read_paths": ["scope/"], "write_paths": ["scope/"],
                       "budget_minor": 0, "may_delegate": False}
        self.child = {"actions": ["READ_REPO"], "resources": ["sandbox"],
                      "read_paths": ["scope/"], "write_paths": ["scope/"],
                      "budget_minor": 0, "may_delegate": False}
    def test_authorized_subset(self):
        self.assertEqual(subset_errors(self.parent, self.child), [])
    def test_reject_action_expansion(self):
        self.child["actions"].append("DEPLOY")
        self.assertIn("actions", subset_errors(self.parent, self.child))
    def test_reject_path_expansion(self):
        self.child["write_paths"].append("other/")
        self.assertIn("write_paths", subset_errors(self.parent, self.child))
    def test_reject_budget_expansion(self):
        self.child["budget_minor"] = 1
        self.assertIn("budget_minor", subset_errors(self.parent, self.child))
    def test_reject_unauthorized_delegation(self):
        self.child["may_delegate"] = True
        self.assertIn("may_delegate", subset_errors(self.parent, self.child))

if __name__ == "__main__":
    unittest.main(verbosity=2)
