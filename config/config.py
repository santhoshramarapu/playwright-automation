import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    base_url: str = "https://blinkit.com"
    headless: bool = True
    browser: str = "chromium"
    default_timeout: int = 15000
    login_phone: str = "9876543210"
    login_otp: str = "1234"
    api_base_url: str = "https://reqres.in"

    @classmethod
    def from_env(cls):
        env_path = Path(__file__).with_name("qa.env")
        env_values = {}

        if env_path.exists():
            for line in env_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                env_values[key.strip()] = value.strip().strip('"').strip("'")

        return cls(
            base_url=os.getenv("BLINKIT_BASE_URL", env_values.get("BLINKIT_BASE_URL", cls.base_url)),
            headless=os.getenv("HEADLESS", env_values.get("HEADLESS", "true")).lower() in {"1", "true", "yes", "on"},
            browser=os.getenv("BROWSER", env_values.get("BROWSER", cls.browser)),
            default_timeout=int(os.getenv("DEFAULT_TIMEOUT", env_values.get("DEFAULT_TIMEOUT", cls.default_timeout))),
            login_phone=os.getenv("LOGIN_PHONE", env_values.get("LOGIN_PHONE", cls.login_phone)),
            login_otp=os.getenv("LOGIN_OTP", env_values.get("LOGIN_OTP", cls.login_otp)),
            api_base_url=os.getenv("API_BASE_URL", env_values.get("API_BASE_URL", cls.api_base_url)),
        )


settings = Settings.from_env()
