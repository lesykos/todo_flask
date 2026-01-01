from flask import Flask, render_template, url_for, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.sqlite3'
db = SQLAlchemy(app)

class Todos(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, nullable=False, default=False)
    date_created = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return '<Todo %r>' % self.id

@app.route("/", methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        todo_title = request.form['title']
        new_todo = Todos(title=todo_title)

        try:
            db.session.add(new_todo)
            db.session.commit()
            return redirect("/")
        except:
            return "There was an issue adding your todo"
    else:
        todos = Todos.query.order_by(Todos.date_created).all()
        return render_template("index.html", todos=todos)

if __name__ == "__main__":
    app.run(debug=True)
