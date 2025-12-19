import uvicorn
from app.Kernel import app
from config.middleware import setup_middleware
from config.settings import env

# Setup middleware
setup_middleware(app)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=env.app_port)