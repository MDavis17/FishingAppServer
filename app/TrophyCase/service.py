from sqlalchemy.orm import Session

import app.TrophyCase.data_provider as data_provider


def get_trophy_case(db: Session, user_id: int):
    return data_provider.get_trophy_case(db, user_id)