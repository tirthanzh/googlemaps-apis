from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from fastapi.responses import JSONResponse
from jose import jwt, JWTError
from datetime import datetime, timedelta
from typing import Optional
from passlib.context import CryptContext
from source.lib.user_database import UserDatabase
from os import getenv

passContext = CryptContext("bcrypt", deprecated="auto")

db_user = UserDatabase()
# print(
#     db_user.add_user(
#         "firstaccount", passContext.hash("account default googlemaps APIs")
#     )
# )


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path == "/auth/login" and request.method.lower() == "post":
            return await self.login_process(request)

        if request.url.path == "/auth/register" and request.method.lower() == "post":
            return await self.register_process(request)
        if request.url.path.startswith("/docs") or "/docs" in request.headers.get(
            "referer"
        ):
            return await call_next(request)
        # Extract token from Authorization header
        token = request.headers.get("Authorization", "").replace("Bearer ", "")

        if not token:
            return JSONResponse(
                {"error": "Unauthorized"},
                status_code=401,
            )

        try:
            # Verify token
            payload = self.verify_token(token)
            request.state.user = payload  # Attach user info to the request state
        except JWTError as e:
            return JSONResponse(
                {"error": "Unauthorized: Invalid or Expired Token"},
                status_code=401,
            )

        response = await call_next(request)
        return response

    def verify_token(self, token: str):
        """
        Verify the token and return the decoded payload.
        """
        try:
            payload = jwt.decode(
                token, getenv("SECRET_KEY"), algorithms=[getenv("ALGORITHM")]
            )
            exp = payload.get("exp")
            if datetime.now() > datetime.fromtimestamp(exp):
                raise JWTError("Token has expired")
            return payload
        except JWTError:
            raise JWTError("Invalid token")

    def create_token(self, username: str, expires_delta: Optional[timedelta] = None):
        """
        Create a JWT token with a default expiration of 12 hours.
        """
        if expires_delta is None:
            expires_delta = timedelta(hours=int(getenv("TOKEN_EXPIRE_HOURS", "12")))
        expire = datetime.now() + expires_delta
        payload = {
            "sub": username,
            "exp": expire.timestamp(),
        }
        token = jwt.encode(payload, getenv("SECRET_KEY"), algorithm=getenv("ALGORITHM"))
        return token

    async def login_process(self, request: Request):
        """
        Simulate login process and return a token.
        """
        form_data = await request.form()  # Expecting JSON payload
        username = form_data.get("username")
        password = form_data.get("password")
        if not username or not password:
            return JSONResponse({"error": "Check your input"}, status_code=401)
        user_pass = db_user.get_password_user(username)
        if user_pass == None:
            print(
                f"[AuthMiddleware] IP: {request.scope.get('client')[0]} failed login username: {username}"
            )
            return JSONResponse(
                {"error": "Invalid username or password"}, status_code=401
            )

        if passContext.verify(password, user_pass):
            token = self.create_token(username)
            print(
                f"[AuthMiddleware] IP: {request.scope.get('client')[0]} success login username: {username}"
            )
            return JSONResponse({"Authorization": f"Bearer {token}"})

        print(
            f"[AuthMiddleware] IP: {request.scope.get('client')[0]} failed login username: {username}"
        )
        return JSONResponse({"error": "Invalid username or password"}, status_code=401)

    async def register_process(self, request: Request):
        form_data = await request.form()  # Expecting JSON payload
        username = form_data.get("username")
        password = form_data.get("password")
        admin_key = form_data.get("admin_key")
        if admin_key != getenv("ADMIN_KEY"):
            print(
                f"[AuthMiddleware] IP: {request.scope.get('client')[0]} failed register username: {username}"
            )
            return JSONResponse(
                {"error": "Invalid admin key"},
                status_code=401,
            )
        if not username or not password:
            return JSONResponse({"error": "Check your input"}, status_code=400)
        if db_user.add_user(username, passContext.hash(password)):
            print(
                f"[AuthMiddleware] IP: {request.scope.get('client')[0]} success login username: {username}"
            )
            return JSONResponse(
                {"Authorization": f"Bearer {self.create_token(username)}"}
            )
        return JSONResponse({"error": "Username already exists"}, status_code=400)
