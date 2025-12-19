# 📚 PaperStack - Reading List Manager

A beautiful, neo-brutalist reading list management application built with Flask and MongoDB. Track your books, organize by tags, and never lose track of what to read next!

![PaperStack Theme](https://img.shields.io/badge/Theme-PaperStack%20Neo%20UI-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-green)
![Flask](https://img.shields.io/badge/Flask-3.0%2B-red)
![MongoDB](https://img.shields.io/badge/MongoDB-Latest-brightgreen)

## ✨ Features

- 📖 **Book Management**: Add, edit, and delete books with ease
- 🏷️ **Tag System**: Organize books with custom tags
- 📊 **Status Tracking**: Track reading status (Unread, Reading, Read)
- ⭐ **Ratings**: Rate books from 0-5 stars
- 📈 **Progress Tracking**: Monitor reading progress percentage
- 🔍 **Search & Filter**: Find books by title, author, notes, status, or tags
- 📝 **Personal Notes**: Add your thoughts and favorite quotes
- 🎨 **PaperStack Neo UI**: Beautiful neo-brutalist paper-card aesthetic
- 📱 **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- 🔐 **User Authentication**: Secure login and registration system

## 🎨 Design Features

- **Neo-brutalist aesthetic** with thick borders and layered shadows
- **Paper-inspired UI** that mimics stacked sheets and sticky notes
- **Color-coded status badges** (Unread, Reading, Read)
- **Smooth animations** with hover lift effects
- **8-point grid system** for consistent spacing
- **Inter & JetBrains Mono** typography

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- MongoDB installed and running locally
- Git (for version control)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/reading-list-manager.git
   cd reading-list-manager
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start MongoDB**
   Make sure MongoDB is running on `localhost:27017`

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   Navigate to `http://127.0.0.1:5000`

## 📁 Project Structure

```
reading-list-manager/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── seeds.py              # Database seeding script
├── static/
│   ├── css/
│   │   └── paperstack.css # PaperStack Neo UI theme
│   └── js/
│       └── main.js       # Frontend JavaScript
├── templates/
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Book list page
│   ├── book_detail.html  # Individual book view
│   ├── book_form.html    # Add/Edit book form
│   ├── login.html        # Login page
│   └── register.html     # Registration page
└── README.md             # This file
```

## 🛠️ Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: MongoDB with PyMongo
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Custom PaperStack Neo UI theme
- **Fonts**: Google Fonts (Inter, JetBrains Mono)

## 📚 Usage

### Register an Account
1. Click "Register" on the login page
2. Choose a username and password
3. Click "Create Account"

### Add Books
1. Click "+ Add New Book" button
2. Fill in book details (title, author, tags, notes, etc.)
3. Click "💾 Save Book"

### Manage Books
- **View**: Click any book card to see full details
- **Edit**: Click "Edit" button on a book
- **Delete**: Click "Delete" button (requires confirmation)
- **Toggle Status**: Cycle through Unread → Reading → Read
- **Rate**: Update star rating (0-5)

### Search & Filter
- Search by title, author, or notes
- Filter by reading status
- Filter by tags

## 🎯 API Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page (book list) |
| `/login` | GET, POST | User login |
| `/register` | GET, POST | User registration |
| `/logout` | GET | User logout |
| `/book/new` | GET, POST | Add new book |
| `/book/edit/<id>` | GET, POST | Edit existing book |
| `/book/<id>` | GET | View book details |
| `/book/<id>/toggle_read` | POST | Toggle reading status |
| `/book/<id>/rate` | POST | Update book rating |
| `/book/delete/<id>` | GET | Delete book |

## 🔧 Configuration

### MongoDB Connection
Edit `app.py` to change MongoDB connection:
```python
app.config["MONGO_URI"] = "mongodb://localhost:27017/reading_list"
```

### Secret Key
For production, change the secret key in `app.py`:
```python
app.secret_key = "your-secure-secret-key-here"
```

## 🎨 Customization

### Theme Colors
Edit CSS variables in `static/css/paperstack.css`:
```css
:root {
  --paper-bg: #faf8f3;
  --accent-blue: #4a90e2;
  --accent-coral: #ff6b6b;
  /* ... more colors */
}
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Neo-brutalist design inspiration
- PaperStack UI concept
- Flask and MongoDB communities

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/YOUR_USERNAME/reading-list-manager](https://github.com/YOUR_USERNAME/reading-list-manager)

---

Made with ❤️ and lots of ☕
