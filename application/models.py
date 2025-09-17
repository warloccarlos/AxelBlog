from . import db
from sqlalchemy.sql import func
from flask_login import UserMixin


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150))
    email = db.Column(db.String(150), unique=True)
    passw = db.Column(db.String(150))
    art = db.relationship('Article')


class Article(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    author = db.Column(db.String(150))
    body = db.Column(db.Text)
    postDate = db.Column(db.DateTime(timezone=True), default=func.current_date())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))


class Comments(db.Model, UserMixin):
    com_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150))
    email = db.Column(db.String(150))
    comment = db.Column(db.Text)
    comDate = db.Column(db.DateTime(timezone=True), default=func.current_date())
    art_id = db.Column(db.Integer, db.ForeignKey('article.id'))


