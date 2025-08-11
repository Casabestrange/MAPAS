from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from .models import Post
from .forms import NewPostForm, ContactForm
from flask_login import login_required
from flask_mail import Message 
from app import mail

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def hola():
    return render_template("index.html")

@main_bp.route("/about")
def about():
    return render_template("about.html")

@main_bp.route("/contact", methods=["GET", "POST"])
def contact():
    form=ContactForm()
    if form.validate_on_submit():
        msg = Message('New Message from your Website Contact Form',
                      sender=form.email.data, # El email del remitente
                      recipients=['jesusdavid12infinix@gmail.com']) 
        msg.body = f"""
        From: {form.name.data} <{form.email.data}>

        Message:
        {form.message.data}
        """
        mail.send(msg)
        flash("Thank you for your message. We will get back to you shortly!")
        return redirect(url_for("main.contact"))
    return render_template("contact.html", title="Contact us", page_title="Contact", form=form)

@main_bp.route("/services")
def services():
     return render_template('services.html', title='Services', page_title='Services')

@main_bp.route('/study')
def study():
    return render_template('study.html', title='Study in Canada', page_title='Study')

@main_bp.route("/work")
def work():
    return render_template("work.html", title="Work in Canada", page_title="Work")

@main_bp.route("/travel")
def travel():
    return render_template("travel.html", title="Travel in Canada", page_title="Travel")

@main_bp.route("/inmigrate")
def inmigrate():
    return render_template("inmigrate.html", title="Permanent Residency", page_title="Inmigrate")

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



    
        