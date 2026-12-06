import unittest
from unittest.mock import patch

from backend.startup_validation import validate_startup_requirements


class StartupValidationExtensionTests(unittest.TestCase):
    @patch("backend.startup_validation.os.path.exists", return_value=True)
    def test_accepts_uppercase_supported_extensions(self, _exists):
        cases = [
            ("pastlog", "capture.LOG"),
            ("mock_livelog", "capture.TXT"),
            ("db", "capture.DB"),
        ]

        for log_type, file_path in cases:
            with self.subTest(log_type=log_type, file_path=file_path):
                self.assertEqual(validate_startup_requirements(log_type, file_path), [])

if __name__ == "__main__":
    unittest.main()
