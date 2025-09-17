from flask import Blueprint, render_template, request, flash, redirect, url_for
from .models import User, Article
from . import db
from flask_bcrypt import Bcrypt
from flask_login import login_user, current_user, logout_user, login_required

auth = Blueprint('auth', __name__)

bf = Bcrypt()


@auth.route('/admin', methods=['POST', 'GET'])
def admin():
    if request.method == 'POST':
        email = request.form.get('email')
        passw = request.form.get('passw')
        user = User.query.filter_by(email=email).first()
        if user:
            if bf.check_password_hash(user.passw, passw):
                login_user(user)
                return redirect(url_for('auth.create'))
        else:
            return redirect(url_for('auth.admin'))
    return render_template('admin.html')


@auth.route('/create', methods=['POST', 'GET'])
@login_required
def create():
    if request.method == 'POST':
        title = request.form.get('title')
        author = request.form.get('author')
        body = request.form.get('body')
        user_id = current_user.id
        new = Article(title=title, author=author, body=body, user_id=user_id)
        db.session.add(new)
        db.session.commit()
        return redirect(url_for('auth.create'))
    return render_template('create.html', user=current_user)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Successfully logged out!', category='success')
    return redirect(url_for('view.index'))

