from pymongo import MongoClient
from datetime import datetime

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client.reading_list

# Create a demo user
user = db.users.find_one({'username': 'demo'})
if not user:
    uid = db.users.insert_one({
        'username': 'demo',
        'password': 'demo',  # for demo only (not hashed)
        'created_at': datetime.utcnow()
    }).inserted_id
else:
    uid = user['_id']

# Sample books
books = [
    {
        'title': 'The Pragmatic Programmer',
        'author': 'Andrew Hunt & David Thomas',
        'notes': 'A must-read for developers.',
        'status': 'read',
        'tags': ['programming', 'career'],
        'rating': 5,
        'progress': 100,
        'owner_id': uid,
        'created_at': datetime.utcnow(),
        'updated_at': datetime.utcnow(),
    },
    {
        'title': 'Deep Work',
        'author': 'Cal Newport',
        'notes': 'Focus deeply without distraction.',
        'status': 'unread',
        'tags': ['self-help', 'productivity'],
        'rating': 0,
        'progress': 0,
        'owner_id': uid,
        'created_at': datetime.utcnow(),
        'updated_at': datetime.utcnow(),
    }
]

db.books.insert_many(books)
print("✅ Seeded demo user & sample books.")
