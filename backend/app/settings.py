import os
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
FRONTEND_DIST = ROOT / "frontend" / "dist"

# Load ROOT/.env (gitignored) into the environment without overriding real env vars.
_env = ROOT / ".env"
if _env.exists():
    for line in _env.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

ADMIN_EMAILS = {e.strip().lower() for e in os.getenv("ADMIN_EMAILS", "").split(",") if e.strip()}


def _secret() -> str:
    """JWT secret from env, else a persistent random key in data/.jwt_secret (gitignored)."""
    if os.getenv("JWT_SECRET"):
        return os.environ["JWT_SECRET"]
    f = DATA / ".jwt_secret"
    if not f.exists():
        DATA.mkdir(exist_ok=True)
        f.write_text(secrets.token_urlsafe(48))
    return f.read_text().strip()


JWT_SECRET = _secret()
JWT_ALGO = "HS256"
TOKEN_HOURS = 24 * 7
