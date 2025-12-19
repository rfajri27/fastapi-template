from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi_limiter import FastAPILimiter
from config.ratelimit import custom_callback, service_name_identifier, redis_connection
from config.settings import env
from config.routes import setup_routes

@asynccontextmanager
async def lifespan(app: FastAPI):
    await FastAPILimiter.init(
        redis_connection,
        prefix=env.app_name,
        identifier=service_name_identifier,
        http_callback=custom_callback,
    )
    yield
    await FastAPILimiter.close()

# Hanya expose OpenAPI/docs di development
if env.app_env.lower() == "development":
    app = FastAPI(lifespan=lifespan)
else:
    app = FastAPI(
        lifespan=lifespan,
        openapi_url=None,
        docs_url=None,
        redoc_url=None,
    )

# Setup routes
setup_routes(app, env)

