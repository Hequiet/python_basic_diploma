from datetime import datetime

import peewee as pw

db = pw.SqliteDatabase('history.db')


class ModelBase(pw.Model):
    created_at = pw.DateField(default=datetime.now())

    class Meta():
        database = db


class History(ModelBase):
    user_id = pw.TextField()
    user_name = pw.TextField()
    request = pw.TextField()


if __name__ == "__main__":
    ModelBase()
    History()
