from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "super_secret_key"  # Needed for session management

# ----------------- Home & About -----------------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

# ----------------- Contact Form -----------------
@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']

        # Save to database
        conn = sqlite3.connect('contact.db')
        c = conn.cursor()
        c.execute("INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)", (name, email, message))
        conn.commit()
        conn.close()

        print(f"New message from {name} ({email}): {message}")
        return f"Thank you, {name}! Your message has been received."
    
    return render_template("contact.html")

# ----------------- Admin Panel -----------------
@app.route("/admin")
def admin_dashboard():
    if not session.get("logged_in"):
        flash("Please login to access admin panel", "danger")
        return redirect(url_for("login_page"))

    return render_template("admin/dashboard.html")

# ----------------- Admin messages -----------------
@app.route("/admin/messages")
def admin_messages():
    if not session.get("logged_in"):
        flash("Please login to access admin panel", "danger")
        return redirect(url_for("login_page"))

    conn = sqlite3.connect("contact.db")
    c = conn.cursor()
    c.execute("SELECT id, name, email, message FROM contacts")
    messages = c.fetchall()
    conn.close()

    return render_template("admin/messages.html", messages=messages)

# ----------------- Login & Logout -----------------
@app.route("/login", methods=["GET", "POST"])
def login_page():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Simple static admin login (can expand later)
        if username == "admin" and password == "1234":
            session["logged_in"] = True
            flash("Logged in successfully!", "success")
            return redirect(url_for("admin_dashboard"))
        else:
            error = "Invalid credentials"
            flash("Invalid username or password", "danger")
            return render_template("login_page.html", error=error)

    return render_template("login_page.html")

@app.route("/logout")
def logout():
    session.pop("logged_in", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("login_page"))

# ----------------- Courses -----------------
@app.route("/courses")
def courses():

    conn = sqlite3.connect("contact.db")
    c = conn.cursor()

    c.execute("SELECT id, title, description, level, duration FROM courses")
    courses = c.fetchall()

    conn.close()

    return render_template("courses.html", courses=courses)


# ----------------- Courses -----------------
@app.route("/add_course", methods=["GET", "POST"])
def add_course():

    # Only admin can add courses
    if not session.get("logged_in"):
        return redirect(url_for("login_page"))

    if request.method == "POST":
        print("POST request received")
        title = request.form["title"]
        description = request.form["description"]
        level = request.form["level"]
        duration = request.form["duration"]

        conn = sqlite3.connect("contact.db")
        c = conn.cursor()
        c.execute(
            "INSERT into courses(title, description, level, duration) VALUES (?,?,?,?)",
            (title, description, level, duration)
        )
        conn.commit()
        conn.close()

        flash("Course added successfully!", "success")
        return redirect(url_for("courses"))
        
    return render_template("add_course.html")

# ----------------- EDIT Courses -----------------
@app.route("/edit-course/<int:course_id>", methods=["GET", "POST"])
def edit_course(course_id):

    # Only admin can edit courses
    if not session.get("logged_in"):
        return redirect(url_for("login_page"))

    conn = sqlite3.connect("contact.db")
    c = conn.cursor()

    if request.method == "POST":
        #Get updated data 
        title = request.form["title"]
        description = request.form["description"]
        level = request.form["level"]
        duration = request.form["duration"]

        #Update the course
        c.execute(
            "UPDATE courses SET title=?, description=?, level=?, duration=? WHERE id=?",
            (title, description, level, duration, course_id)
        )
        conn.commit()
        conn.close()

        #Redirecting to Course List
        return redirect(url_for("courses"))

    # Fetch course to the prefill form
    c.execute("SELECT title, description, level, duration FROM courses WHERE id=?", (course_id,))
    course = c.fetchone()
    conn.close()

    if not course:
        return "Coures not found", 404

    # Render same template but pass exixting data
    return render_template("add_course.html", course=course, edit=True, course_id=course_id)

# ----------------- DELETE Courses -----------------
@app.route("/delete_course/<int:course_id>")
def delete_course(course_id):

    if not session.get("logged_in"):
        return redirect(url_for("login_page"))

    conn = sqlite3.connect("contact.db")
    c = conn.cursor()

    c.execute("DELETE FROM courses where id = ?", (course_id,))
    conn.commit()
    conn.close()

    flash("Course deleted successfully!", "danger")
    return redirect(url_for("courses"))

# ----------------- Run App -----------------
if __name__ == "__main__":
    app.run(debug=True)
