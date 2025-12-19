from fastapi_limiter.depends import RateLimiter
from fastapi import Depends

def setup_routes(app, env):
    @app.get("/", dependencies=[Depends(RateLimiter(times=60, seconds=60))])
    def read_root():
        return {
            "app_name": env.app_name,
            "app_version": env.app_version,
        }
