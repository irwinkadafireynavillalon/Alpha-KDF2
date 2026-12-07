import unittest

from alpha_maintenance.policy import evaluate_change


class MaintenancePolicyTests(unittest.TestCase):
    def test_empty_change_is_rejected(self):
        result = evaluate_change([])
        self.assertEqual(result["decision"], "reject")
        self.assertFalse(result["can_stage_branch"])

    def test_path_traversal_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_change(["../outside.txt"])

    def test_regular_change_requires_pull_request(self):
        result = evaluate_change(["docs/guide.md"])
        self.assertEqual(result["decision"], "pull_request")
        self.assertTrue(result["can_stage_branch"])
        self.assertFalse(result["can_merge"])

    def test_protected_change_is_blocked_without_authorization(self):
        result = evaluate_change(["CyberLab/config/cyberlab.json"])
        self.assertEqual(result["decision"], "blocked")
        self.assertFalse(result["can_stage_branch"])

    def test_authorized_protected_change_still_requires_owner_review(self):
        result = evaluate_change(
            ["CyberLab/config/cyberlab.json"], authorization_granted=True
        )
        self.assertEqual(result["decision"], "owner_review")
        self.assertTrue(result["can_stage_branch"])
        self.assertFalse(result["can_merge"])

    def test_core_and_android_build_changes_are_critical(self):
        result = evaluate_change([
            "Alpha/core/orchestrator.py",
            "app/build.gradle.kts",
        ])
        self.assertEqual(result["decision"], "owner_review")
        self.assertFalse(result["can_merge"])


if __name__ == "__main__":
    unittest.main()
