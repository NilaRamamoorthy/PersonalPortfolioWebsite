from flask import Flask, render_template

app = Flask(__name__)

# Sample Data
name = "John Doe"
skills = ["Python", "Flask", "JavaScript", "HTML", "CSS"]
projects = [
    {"title": "Portfolio Website", "description": "Personal portfolio built with Flask"},
    {"title": "Blog Platform", "description": "A simple blog with user login"},
    {"title": "To-Do App", "description": "Track your daily tasks"}
]
available_for_hire = True

@app.route("/")
def home():
    return render_template("home.html", name=name, available=available_for_hire)

@app.route("/about")
def about():
    return render_template("about.html", name=name, skills=skills)

@app.route("/projects")
def project_page():
    return render_template("projects.html", projects=projects)

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=False)
