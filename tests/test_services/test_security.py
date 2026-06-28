"""
安全模块测试

测试密码哈希、JWT令牌功能
"""

import pytest
from datetime import timedelta

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
)


class TestHashPassword:
    def test_hash_returns_string(self):
        result = hash_password("mypassword123")
        assert isinstance(result, str)

    def test_hashed_not_equal_plaintext(self):
        hashed = hash_password("mypassword123")
        assert hashed != "mypassword123"

    def test_different_passwords_produce_different_hashes(self):
        h1 = hash_password("password1")
        h2 = hash_password("password2")
        assert h1 != h2

    def test_same_password_produces_same_hash(self):
        h1 = hash_password("samepass")
        h2 = hash_password("samepass")
        assert verify_password("samepass", h1) is True
        assert verify_password("samepass", h2) is True


class TestVerifyPassword:
    def test_verify_correct_password(self):
        assert verify_password("mypassword123", hash_password("mypassword123")) is True

    def test_verify_incorrect_password(self):
        assert verify_password("wrongpassword", hash_password("mypassword123")) is False

    def test_verify_empty_password(self):
        assert verify_password("", hash_password("test")) is False


class TestCreateAccessToken:
    def test_create_and_decode_token(self):
        payload = {"sub": "user-123", "role": "student"}
        token = create_access_token(data=payload)
        assert token is not None
        decoded = decode_access_token(token)
        assert decoded["sub"] == "user-123"
        assert decoded["role"] == "student"

    def test_custom_expiry(self):
        payload = {"sub": "user-456"}
        token = create_access_token(data=payload, expires_delta=timedelta(minutes=5))
        decoded = decode_access_token(token)
        assert decoded["sub"] == "user-456"

    def test_invalid_token_returns_none(self):
        assert decode_access_token("invalid.jwt.token") is None

    def test_malformed_token_returns_none(self):
        assert decode_access_token("!!!") is None
