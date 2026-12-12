import os
import unittest
from unittest.mock import patch

from pydantic import ValidationError

from src.config import Settings

_REQUIRED_ENV = {
    "DATABASE_URL": "postgresql://user:pass@example.com:5432/db",
    "SECRET_KEY": "test-secret",
    "R2_WORKER_URL": "https://r2.example.com",
    "R2_UPLOAD_KEY": "test-key",
}


def _settings_with_cors(value: str) -> Settings:
    with patch.dict(os.environ, {**_REQUIRED_ENV, "CORS_ORIGINS": value}, clear=True):
        return Settings(_env_file=None)


class CorsOriginsSettingsTests(unittest.TestCase):
    def test_single_origin(self) -> None:
        self.assertEqual(_settings_with_cors("https://a.example.com").CORS_ORIGINS, ["https://a.example.com"])

    def test_comma_separated_origins(self) -> None:
        settings = _settings_with_cors("https://a.example.com, https://b.example.com,")
        self.assertEqual(settings.CORS_ORIGINS, ["https://a.example.com", "https://b.example.com"])

    def test_json_array_origins(self) -> None:
        settings = _settings_with_cors('["https://a.example.com", "https://b.example.com"]')
        self.assertEqual(settings.CORS_ORIGINS, ["https://a.example.com", "https://b.example.com"])

    def test_invalid_json_array_is_rejected(self) -> None:
        with self.assertRaises(ValidationError):
            _settings_with_cors("[https://a.example.com]")

    def test_default_when_unset(self) -> None:
        with patch.dict(os.environ, _REQUIRED_ENV, clear=True):
            self.assertEqual(Settings(_env_file=None).CORS_ORIGINS, ["http://localhost:8080"])


if __name__ == "__main__":
    unittest.main()
