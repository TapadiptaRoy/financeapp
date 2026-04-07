POST /login
Description
Authenticate user and return JWT token.
Request Body
{
  "username": "string",
  "password": "string"
}
Response (200 OK)
{
  "access_token": "your_jwt_token"
}
Errors
401 Unauthorized → Invalid credentials

