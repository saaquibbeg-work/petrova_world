import uuid
from fastapi import Request
from petrova_logger.context import set_request_id
from petrova_logger.loggger import log


async def request_id_middleware(request: Request, call_next):

    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    set_request_id(request_id)

    log.info("Incoming request", method=request.method, path=request.url.path)

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id

    log.info(
        "Request completed",
        status_code=response.status_code,
    )

    return response
