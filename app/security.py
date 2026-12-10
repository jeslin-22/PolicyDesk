"""Passwords, login, sessions and role checks."""

import base64
import hashlib
import hmac
import secrets

import jwt

from app import repo
from app.db import Database
from app.domain import AuthError, Forbidden, User

SCRYPT_N, SCRYPT_R, SCRYPT_P = 2**14, 8, 1
SCRYPT_SALT_BYTES = 16
SCRYPT_KEY_BYTES = 64
MAX_FAILED_LOGINS = 5
LOCK_SECONDS = 15 * 60
LOGIN_FAILED = "Email or password is wrong, or the account is locked."
TOKEN_INVALID = "Please sign in again."


def _scrypt(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
        dklen=SCRYPT_KEY_BYTES,
    )


def hash_password(password: str) -> str:
    """Return a salted scrypt hash suitable for storing in the user table."""
    salt = secrets.token_bytes(SCRYPT_SALT_BYTES)
    digest = _scrypt(password, salt)
    return (
        f"scrypt${base64.b64encode(salt).decode('ascii')}"
        f"${base64.b64encode(digest).decode('ascii')}"
    )


def verify_password(password: str, stored: str) -> bool:
    try:
        scheme, salt_text, digest_text = stored.split("$")
        if scheme != "scrypt":
            return False
        salt = base64.b64decode(salt_text, validate=True)
        expected = base64.b64decode(digest_text, validate=True)
    except (TypeError, ValueError, UnicodeError):
        return False

    if len(salt) != SCRYPT_SALT_BYTES or len(expected) != SCRYPT_KEY_BYTES:
        return False

    return hmac.compare_digest(_scrypt(password, salt), expected)


_DUMMY_HASH = hash_password(secrets.token_urlsafe(16))


def authenticate(db: Database, email: str, password: str, now: float) -> User:
    """Return an authenticated user or raise the same error for every failure."""
    user: User | None = None
    with db.session(write=True) as conn:
        found = repo.get_login_row(conn, email)
        if found is None:
            verify_password(password, _DUMMY_HASH)
        else:
            candidate, row = found
            correct = verify_password(password, row["password_hash"])
            locked_until = float(row["locked_until"] or 0)
            locked = locked_until > now

            if correct and not locked:
                user = candidate
                repo.set_login_state(conn, candidate.id, 0, 0)
                repo.add_audit(
                    conn, candidate.tenant_id, candidate.id, "login", "ok", now
                )
            elif not locked:
                failures = 0 if locked_until else int(row["failed_logins"])
                failures += 1
                new_locked_until = (
                    now + LOCK_SECONDS if failures >= MAX_FAILED_LOGINS else 0
                )
                repo.set_login_state(
                    conn, candidate.id, failures, new_locked_until
                )
                if new_locked_until:
                    repo.add_audit(
                        conn,
                        candidate.tenant_id,
                        candidate.id,
                        "account_locked",
                        "",
                        now,
                    )

    if user is None:
        raise AuthError(LOGIN_FAILED)
    return user


def issue_token(user: User, secret: str, now: float, minutes: int) -> str:
    claims = {
        "sub": user.id,
        "iat": int(now),
        "exp": int(now + minutes * 60),
    }
    return jwt.encode(claims, secret, algorithm="HS256")


def user_from_token(db: Database, token: str, secret: str) -> User:
    """Validate the token and fetch the user's current database record."""
    try:
        claims = jwt.decode(
            token,
            secret,
            algorithms=["HS256"],
            options={"require": ["sub", "exp"]},
        )
    except jwt.InvalidTokenError as error:
        raise AuthError(TOKEN_INVALID) from error

    subject = claims.get("sub")
    if not isinstance(subject, str) or not subject:
        raise AuthError(TOKEN_INVALID)

    with db.session() as conn:
        user = repo.get_user(conn, subject)
    if user is None:
        raise AuthError(TOKEN_INVALID)
    return user


def require_role(user: User, *roles: str) -> None:
    if user.role not in roles:
        raise Forbidden("Your role is not allowed to do this.")
