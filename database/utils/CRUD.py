from typing import Dict, List, TypeVar

from peewee import ModelSelect

from database.common.models import ModelBase
from ..common.models import db

T = TypeVar("T")


def _store_date(db: db, model: T, *data: List[Dict]) -> None:
    with db.atomic():
        model.insert_many(*data).execute()


def _retrieve_data(db: db, model: T, *columns: ModelBase, id_user) -> ModelSelect:
    with db.atomic():
        response = model.select(*columns).order_by(model.id.desc()).limit(10).where(model.user_id == id_user)

    return response


class CRUDInterface():
    @staticmethod
    def create():
        return _store_date

    @staticmethod
    def retrieve(id_user):
        return _retrieve_data

if __name__=="__main__":
    _store_date()
    _retrieve_data()
    CRUDInterface()
