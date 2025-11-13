from flask import render_template, redirect, url_for, request
from flask import session, flash, abort
from app import app
from functools import wraps
from app.services.UserService import *


def reqlogged(f):
    @wraps(f)
    def wrap(*args,**kwargs):
        if 'logged' in session:
            return f(*args,**kwargs)
        flash("Denied, you need to login...")
        return redirect(url_for('login'))
    return wrap

def reqrole(role):
    def wrap(f):
        @wraps(f)
        def verifyRole(*args, **kwargs):
            if 'logged' in session:
                if session.get('role') != role:
                    abort(403)
                return f(*args, **kwargs)
            return redirect(url_for('login'))
        return verifyRole
    return wrap

us = UserService()

class LoginController:
    @app.route('/login', methods=["GET","POST"])
    def login():
        msg_error = None
        if request.method == 'POST':
            user = us.login(request.form['username'],request.form['password'])
            if user:
                session['logged']= True
                session['username'] = user.username
                session['role'] = user.role
                return redirect(url_for('index'))
            else:
                msg_error = 'Invalid Credentials'
        return render_template('login.html', msg_error=msg_error)


    @app.route('/signin', methods=['GET', 'POST'])
    def signin():
        msg_err = None
        if request.method == 'POST':
            res = us.signin(request.form['username'],request.form['password'])
            if res:
                session["logged"]= True
                session['username'] = request.form["username"]
                session['role'] = 'lecteur'
                return redirect(url_for('index'))
            else:
                return render_template('signin.html', msg_err="creation error")
        else:
            return render_template('signin.html',msg_err=None)


    @app.route('/logout')
    def logout():
        session.clear()
        flash('Successfully logged out...')
        return redirect(url_for('login'))




        
