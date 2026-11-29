from datetime import datetime
from typing import Any, Dict, List, Set

from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

import app.Species.data_provider as species_data
from app.models.db_models import CatchEntry
from app.models.db_models import Species as SpeciesRow
from app.models.db_models import Trip
from app.models.log import TripStatus


def get_trophy_case(db: Session, user_id: int) -> Dict[str, Any]:
    now = datetime.utcnow()
    year_start = datetime(now.year, 1, 1)
    year_end = datetime(now.year + 1, 1, 1)

    total_catches = (
        db.query(func.count(CatchEntry.id))
        .filter(CatchEntry.user_id == user_id)
        .scalar()
        or 0
    )

    species_caught = (
        db.query(func.count(func.distinct(CatchEntry.species)))
        .filter(CatchEntry.user_id == user_id)
        .scalar()
        or 0
    )

    personal_bests_this_year = (
        db.query(func.count(CatchEntry.id))
        .filter(
            CatchEntry.user_id == user_id,
            CatchEntry.is_catch_pb.is_(True),
            CatchEntry.date_time >= year_start,
            CatchEntry.date_time < year_end,
        )
        .scalar()
        or 0
    )

    trips_completed = (
        db.query(func.count(Trip.id))
        .filter(
            Trip.user_id == user_id,
            Trip.status == TripStatus.Completed.value,
        )
        .scalar()
        or 0
    )

    aggregation = (
        db.query(
            CatchEntry.species,
            func.count(CatchEntry.id).label("total_caught"),
            func.max(CatchEntry.length).label("personal_best_length"),
        )
        .filter(CatchEntry.user_id == user_id)
        .group_by(CatchEntry.species)
        .all()
    )

    species_names = [row.species for row in aggregation]
    species_by_name: Dict[str, SpeciesRow] = {}
    if species_names:
        species_rows = (
            db.query(SpeciesRow)
            .options(joinedload(SpeciesRow.group))
            .filter(SpeciesRow.name.in_(species_names))
            .all()
        )
        species_by_name = {row.name: row for row in species_rows}

    favorite_ids: Set[int] = species_data.get_user_favorite_species_ids(db, user_id)

    species_items: List[Dict[str, Any]] = []
    for row in aggregation:
        catalog = species_by_name.get(row.species)
        species_id = catalog.id if catalog else None
        species_items.append(
            {
                "speciesId": species_id,
                "name": row.species,
                "scientificName": catalog.scientific_name if catalog else None,
                "image": catalog.image if catalog else None,
                "group": catalog.group.name if catalog and catalog.group else None,
                "isFavorite": species_id is not None and species_id in favorite_ids,
                "totalCaught": int(row.total_caught),
                "personalBestLength": (
                    float(row.personal_best_length)
                    if row.personal_best_length is not None
                    else None
                ),
                "lengthUnits": catalog.length_units if catalog else "in",
            }
        )

    return {
        "stats": {
            "speciesCaught": int(species_caught),
            "personalBestsThisYear": int(personal_bests_this_year),
            "totalCatches": int(total_catches),
            "tripsCompleted": int(trips_completed),
        },
        "species": species_items,
    }