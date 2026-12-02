from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import app.Auth.controller as auth_controller
import app.Catch.controller as catch_controller
import app.Trips.controller as trips_controller
import app.Species.controller as species_controller
import app.MarineData.controller as marine_controller
import app.Locations.controller as locations_controller
import app.TrophyCase.controller as trophy_case_controller
import app.FeatureFlags.controller as feature_flags_controller
import app.FeatureFlags.models  # noqa: F401
from app.Auth.database import Base, engine


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files directory for serving images
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_controller.router, prefix="/auth", tags=["auth"])
app.include_router(catch_controller.router, prefix="/catch", tags=["catch"])
app.include_router(trips_controller.router, prefix="/trips", tags=["trips"])
app.include_router(species_controller.router, prefix="/species", tags=["species"])
app.include_router(marine_controller.router, prefix="/marine", tags=["marine"])
app.include_router(locations_controller.router, prefix="/locations", tags=["locations"])
app.include_router(
    trophy_case_controller.router, prefix="/trophy-case", tags=["trophy-case"]
)
app.include_router(
    feature_flags_controller.router,
    prefix="/feature-flags",
    tags=["feature-flags"],
)
