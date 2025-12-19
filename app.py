from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"

# MongoDB configuration
app.config["MONGO_URI"] = "mongodb://localhost:27017/reading_list"
mongo = PyMongo(app)

# ------------------------------------------------------
# Inject user (fix for 'current_user' undefined in Jinja)
# ------------------------------------------------------
@app.context_processor
def inject_user():
    return dict(current_user=session.get("user"))

# ------------------------------------------------------
# Home - show all books for the logged-in user
# ------------------------------------------------------
@app.route("/")
def index():
    if "user" not in session:
        return redirect(url_for("login"))

    user = session["user"]
    query = {"owner_id": user["_id"]}

    # Template uses query param names: q, status, tag
    q = request.args.get("q")
    status = request.args.get("status")
    tag = request.args.get("tag")

    # If a free-text q is provided, search title/author/notes (case-insensitive)
    if q:
        query["$or"] = [
            {"title": {"$regex": q, "$options": "i"}},
            {"author": {"$regex": q, "$options": "i"}},
            {"notes": {"$regex": q, "$options": "i"}},
        ]
    if status:
        query["status"] = status
    if tag:
        query["tags"] = tag

    books = list(mongo.db.books.find(query))

    # Convert ObjectId -> str for templates (avoids using str() inside Jinja)
    for b in books:
        if b and b.get("_id") is not None:
            b["_id"] = str(b["_id"])

    return render_template("index.html", books=books, user=user, q=q, status=status, tag=tag)

# ------------------------------------------------------
# Register
# ------------------------------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        existing = mongo.db.users.find_one({"username": username})
        if existing:
            return "Username already exists"

        mongo.db.users.insert_one({
            "username": username,
            "password": password,
            "created_at": datetime.utcnow()
        })
        return redirect(url_for("login"))
    return render_template("register.html")

# ------------------------------------------------------
# Login
# ------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = mongo.db.users.find_one({"username": username, "password": password})
        if user:
            session["user"] = {"_id": str(user["_id"]), "username": username}
            return redirect(url_for("index"))
        return "Invalid credentials"
    return render_template("login.html")

# ------------------------------------------------------
# Logout
# ------------------------------------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ------------------------------------------------------
# Add / Edit Book
# ------------------------------------------------------
@app.route("/book/new", methods=["GET", "POST"])
@app.route("/book/edit/<book_id>", methods=["GET", "POST"])
def book_form(book_id=None):
    if "user" not in session:
        return redirect(url_for("login"))

    user_id = session["user"]["_id"]
    book = mongo.db.books.find_one({"_id": ObjectId(book_id)}) if book_id else None
    # Keep original ObjectId for update operations
    original_book_id = book["_id"] if book else None
    # stringify id for template usage
    if book and book.get("_id") is not None:
        book["_id"] = str(book["_id"])

    if request.method == "POST":
        data = {
            "title": request.form["title"],
            "author": request.form.get("author", ""),
            "notes": request.form.get("notes", ""),
            "status": request.form.get("status", "unread"),
            "rating": int(request.form.get("rating", 0)),
            "progress": int(request.form.get("progress", 0)),
            "tags": [t.strip() for t in request.form.get("tags", "").split(",") if t.strip()],
            "updated_at": datetime.utcnow(),
            "owner_id": user_id
        }

        if book:
            mongo.db.books.update_one({"_id": original_book_id}, {"$set": data})
        else:
            data["created_at"] = datetime.utcnow()
            mongo.db.books.insert_one(data)

        return redirect(url_for("index"))

    if book:
        book["tags_str"] = ", ".join(book.get("tags", []))
    return render_template("book_form.html", book=book)

# ------------------------------------------------------
# View Book + Recommendations
# ------------------------------------------------------
@app.route("/book/<book_id>")
def view_book(book_id):
    book = mongo.db.books.find_one({"_id": ObjectId(book_id)})
    if not book:
        return "Book not found"

    tags = book.get("tags", [])
    recs = []
    if tags:
        recs = list(mongo.db.books.find({
            "_id": {"$ne": book["_id"]},
            "tags": {"$in": tags}
        }).limit(5))

    # stringify ids for templates
    if book.get("_id") is not None:
        book["_id"] = str(book["_id"])
    for r in recs:
        if r and r.get("_id") is not None:
            r["_id"] = str(r["_id"])

    return render_template("book_detail.html", book=book, recs=recs)

# ------------------------------------------------------
# Toggle Read/Unread (AJAX)
# ------------------------------------------------------
@app.route("/book/<book_id>/toggle_read", methods=["POST"])
def toggle_read(book_id):
    book = mongo.db.books.find_one({"_id": ObjectId(book_id)})
    if not book:
        return redirect(url_for("index"))

    # Cycle through statuses: unread -> reading -> read -> unread
    current_status = book.get("status", "unread")
    if current_status == "unread":
        new_status = "reading"
    elif current_status == "reading":
        new_status = "read"
    else:
        new_status = "unread"
    
    mongo.db.books.update_one({"_id": ObjectId(book_id)}, {"$set": {"status": new_status}})
    return redirect(url_for("view_book", book_id=book_id))

# ------------------------------------------------------
# Rate Book
# ------------------------------------------------------
@app.route("/book/<book_id>/rate", methods=["POST"])
def rate_book(book_id):
    rating = int(request.form.get("rating", 0))
    mongo.db.books.update_one({"_id": ObjectId(book_id)}, {"$set": {"rating": rating}})
    return redirect(url_for("view_book", book_id=book_id))

# ------------------------------------------------------
# Delete Book
# ------------------------------------------------------
@app.route("/book/delete/<book_id>")
def delete_book(book_id):
    mongo.db.books.delete_one({"_id": ObjectId(book_id)})
    return redirect(url_for("index"))

# ------------------------------------------------------
# Run the app
# ------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
