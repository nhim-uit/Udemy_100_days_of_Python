from flask import Flask, render_template, redirect, url_for, request
from flask_ckeditor import CKEditorField
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from flask_bootstrap import Bootstrap5
from wtforms.fields.simple import StringField, SubmitField
from wtforms.validators import DataRequired

app = Flask('__name__')
app.config['SECRET_KEY'] = 'sadk12321lkh'
Bootstrap5(app)


# create database
class Base(DeclarativeBase):
    pass


# connect to the database:
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///post.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)

# login manager
# login_manager = LoginManager()
# login_manager.init_app(app)


class BlogPost(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String)
    content: Mapped[str] = mapped_column(String)
    author: Mapped[str] = mapped_column(String)
    date: Mapped[str] = mapped_column(String)
    subtitle: Mapped[str] = mapped_column(String)


with app.app_context():
    db.create_all()


class BlogForm(FlaskForm):
    title = StringField('Blog title', validators=[DataRequired()])
    subtitle = StringField('Subtitle', validators=[DataRequired()])
    content = CKEditorField('Content', validators=[DataRequired()])
    name = StringField('Author name:', validators=[DataRequired()])
    url = StringField('Url', validators=[DataRequired()])
    submit = SubmitField('Submit post')


@app.route('/insert', methods=['GET', 'POST'])
def insert():
    blog = BlogPost(
        title='test',
        content='123',
        author='alex',
        date='11 Jan',
        subtitle='checkout my post',
    )
    db.session.add(blog)
    db.session.commit()
    return redirect(url_for('home'))


@app.route('/')
def home():
    blogs = db.session.execute(db.select(BlogPost)).scalars().all()
    return render_template('index.html', blogs=blogs)


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/signup')
def signup():
    return render_template('signup.html')


@app.route('/get_blog')
def get_blog():
    id = request.args.get('id')
    blog = db.get_or_404(BlogPost, id)

    if blog:
        return render_template('Blog.html', blog=blog)


@app.route('/create')
def create():
    return render_template('make-post.html')


if __name__ == '__main__':
    app.run(debug=True)
