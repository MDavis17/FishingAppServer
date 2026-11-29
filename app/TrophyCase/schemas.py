from typing import List, Optional

from pydantic import BaseModel


class TrophyCaseStats(BaseModel):
    speciesCaught: int
    personalBestsThisYear: int
    totalCatches: int
    tripsCompleted: int


class TrophyCaseSpeciesItem(BaseModel):
    speciesId: Optional[int] = None
    name: str
    scientificName: Optional[str] = None
    image: Optional[str] = None
    group: Optional[str] = None
    isFavorite: bool
    totalCaught: int
    personalBestLength: Optional[float] = None
    lengthUnits: Optional[str] = None


class TrophyCaseResponse(BaseModel):
    stats: TrophyCaseStats
    species: List[TrophyCaseSpeciesItem]