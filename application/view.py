from flask import render_template, Blueprint
from .models import Article

view = Blueprint('view', __name__)


@view.route('/')
def index():
    return render_template('index.html')


@view.route('/gallery')
def gallery():
    return render_template('gallery.html')


@view.route('/videos')
def videos():
    return render_template('videos.html')


@view.route('/articles')
def articles():
    data = Article.query.all()
    return render_template('articles.html', data=data)


@view.route('/article/<aid>')
def article(aid):
    data = Article.query.filter_by(id=aid).first()
    return render_template('article.html', data=data)


@view.route('/about')
def about():
    return render_template('about.html')


@view.route('/contact')
def contact():
    return render_template('contact.html')
