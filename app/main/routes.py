from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from .models import Post
from .forms import NewPostForm
from flask_login import login_required

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def hola():
    return render_template("index.html")

@main_bp.route("/about")
def about():
    return render_template("about.html")

@main_bp.route("/contact")
def contact():
    return render_template("/contact.html")

@main_bp.route("/payments")
def payments():
    return render_template("/payments.html")

@main_bp.route("/blog")
def blog():
    posts = Post.query.all()
    return render_template("blog.html", posts=posts)

@main_bp.route('/blog/new', methods=['GET', 'POST' ])
@login_required
def new_post():
    form = form = NewPostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data)
        db.session.add(post)
        db.session.commit()
        return redirect(url_for('main.blog'))
    
    return render_template('New_post.html', form=form)

@main_bp.route('/blog/delete/<int:post_id>', methods=["POST"])
@login_required
def delete_post(post_id):
    post_a_eliminar = Post.query.get_or_404(post_id)
    db.session.delete(post_a_eliminar)
    db.session.commit()
    return redirect(url_for('main.blog'))     

@main_bp.route("/blog/edit/<int:post_id>", methods =['GET','POST'])
@login_required
def edit_post(post_id):
    post = Post.query.get_or_404(post_id)
    form = NewPostForm(obj=post)
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        db.session.commit()
        return redirect(url_for("main.blog"))

    form.title.data = post.title
    form.content.data = post.content
    
    return render_template("edit_post.html", form=form)


    
        