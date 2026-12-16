import importlib.util
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("mimic_x_router", ROOT / "scripts" / "mimic_x_router.py")
assert SPEC and SPEC.loader
router = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = router
SPEC.loader.exec_module(router)


class RouterTests(unittest.TestCase):
    def test_android_emulator_failure_routes_debug_and_repo_quality(self):
        names = {item["skill"] for item in router.select_skills("Android emulator build fails in GitHub Actions; debug the error")}
        self.assertIn("systematic-debugging", names)
        self.assertIn("repository-quality", names)

    def test_frontend_dashboard_routes_design_and_engineering(self):
        names = {item["skill"] for item in router.select_skills("Build a responsive React dashboard interface")}
        self.assertIn("frontend-design", names)
        self.assertIn("frontend-engineering", names)

    def test_auth_api_routes_security_and_api_design(self):
        names = {item["skill"] for item in router.select_skills("Design a secure REST API with authentication and token handling")}
        self.assertIn("api-design", names)
        self.assertIn("security-review", names)

    def test_router_caps_specialists(self):
        self.assertLessEqual(len(router.select_skills("Build an app with UI design, API, tests, security, performance, CI and debugging")), 5)

    def test_unknown_task_returns_no_specialist(self):
        self.assertEqual(router.select_skills("Tell me a joke"), [])


if __name__ == "__main__":
    unittest.main()
