from fastapi import FastAPI

from pitso_tel.api.routes.health import router as health_router
from pitso_tel.config import Settings, get_settings


def create_app(settings: Settings | None = None) -> FastAPI:
    app_settings = settings or get_settings()
    application = FastAPI(title=app_settings.app_name)
    application.include_router(health_router)
    return application


app = create_app()
