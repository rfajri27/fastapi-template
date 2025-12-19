from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import HTTPException


class HTTPStatusCode:
    """A centralized class for managing common HTTP status codes."""
    # 4xx Client Errors
    BAD_REQUEST = 400            # Malformed request syntax
    UNAUTHORIZED = 401           # Authentication required/failed
    FORBIDDEN = 403              # Authenticated, but unauthorized to access
    NOT_FOUND = 404              # Resource not found
    METHOD_NOT_ALLOWED = 405     # HTTP method not supported
    CONFLICT = 409               # Resource conflict (e.g., trying to create a duplicate)
    UNPROCESSABLE_ENTITY = 422   # Valid request, but semantically erroneous (e.g., validation failure)
    
    # 5xx Server Errors
    INTERNAL_SERVER_ERROR = 500  # Generic server error
    SERVICE_UNAVAILABLE = 503    # Server is temporarily down/overloaded
    
    # 2XX Sucsess
    OK = 200                     # Standard success for GET requests.
    CREATED = 201                # Resource created successfully (POST request).
    ACCEPTED = 202               # Request accepted, but processing hasn't finished.
    NO_CONTENT = 204             # Successful, but no content to return (e.g., DELETE request)

def response_error(
    msg: str = "Bad Request",
    code: int = HTTPStatusCode.BAD_REQUEST
):
    """Raise HTTPException with structured payload."""
    raise HTTPException(status_code=code, detail=msg)


def response_success(data, code: int = HTTPStatusCode.OK, metadata=None, msg: str = "Success"):
    """Return a uniform success JSON response."""
    payload = {"status": code, 
               "data": data, 
               "metadata": metadata, 
               "message": msg}
    return JSONResponse(status_code=code, content=jsonable_encoder(payload))
