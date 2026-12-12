from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

# Per-client-IP rate limiter. Limits are configured in Config (RATE_LIMIT).
limiter = Limiter(key_func=get_remote_address)
