<<<<<<< HEAD
# LibraryApp-Python-Flask-OOP-Learning-Project
A hands-on Python Flask project that teaches how Object-Oriented Programming (OOP), HTML/CSS frontend design, and Flask backend logic come together to create a small yet beautiful web application — a digital library where users can rent books and librarians can manage rentals.
=======
📚 LibraryApp — Learn Flask, OOP, and Web Development by Building a Real Project

A beginner-friendly Python Flask project that helps you learn Object-Oriented Programming (OOP), HTML/CSS, and Flask backend logic — all while creating your own interactive Digital Library.

🌟 Overview

Welcome to LibraryApp, a fun and educational project designed for students and Python learners who want to learn by doing.

In this project, you’ll build a mini library management system where users can:

Browse available books by category,

Rent a book with their name and duration, and

Let the librarian dashboard show who rented which book.

It’s a simple, elegant project that connects all the dots — Python classes → Flask routes → HTML templates → CSS design.

✨ Key Features

✅ OOP-Based Design — Learn how classes and inheritance make clean, reusable code.
✅ Dynamic Flask App — Handle routes, templates, and user input seamlessly.
✅ Smart Book Availability — Rented books automatically disappear from the homepage.
✅ Librarian Dashboard — View who rented which book, for how long, with thumbnails.
✅ JSON Storage — Lightweight data persistence without a database.
✅ Stylish Frontend — Clean UI with responsive grid layout and hover animations.

🧠 What You’ll Learn

This project is more than a demo — it’s a complete learning experience.
You’ll practice:

Concept	What You’ll Learn
🧩 Python OOP	Defining classes (Book), inheritance (HistoryBook, StoryBook, etc.)
⚙️ Flask	Creating routes, handling forms, rendering HTML templates
🗂️ JSON Data	Reading, writing, and managing data safely
🎨 Frontend Design	Using HTML & CSS to create interactive, modern layouts
🧮 App Logic	How to hide rented books dynamically using backend filtering

LibraryApp_Python-Flask-HTML-CSS-OOP_Learning/
│
├── app.py                  # Main Flask application (backend logic)
├── data.json               # Stores rented book records
│
├── static/
│   ├── style.css           # Custom CSS for UI design
│   └── assets/             # Book cover images
│
├── templates/
│   ├── index.html          # Homepage (Library View)
│   └── rentals.html        # Librarian Dashboard
│
└── README.md               # Project documentation


🚀 Getting Started
1️⃣ Clone this repository
git clone https://github.com/yourusername/LibraryApp_Python-Flask-HTML-CSS-OOP_Learning.git
cd LibraryApp_Python-Flask-HTML-CSS-OOP_Learning


2️⃣ Create and activate a virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate


3️⃣ Install dependencies
pip install flask


4️⃣ Run the app
python app.py
Then open your browser and visit 👉 http://127.0.0.1:5000

🧭 How It Works

Home Page (index.html)
Displays all available books by category (History, Politics, Magazines, Stories).
When a user clicks “Rent”, a form pops up asking for:

Their name 👤

Rental duration (in days) ⏳

Rent Logic (app.py)
Once rented, the book’s info is stored in data.json, and the book disappears from the homepage.

Librarian Dashboard (/view_rentals)
Displays a stylish grid of rented books showing:

Book cover thumbnail 📘

Title, renter’s name, and duration 🕒

🧑‍🎓 Learning Goals

By completing this project, you’ll understand:

How Flask ties Python logic with HTML templates.

How OOP keeps your backend organized.

How JSON works as a simple database alternative.

How to make dynamic pages using template variables and Jinja2.

How to style and structure a real-world web app UI.


============================================================


📸 Screenshots (Add Yours!)
Homepage	Rent Modal	Librarian Dashboard


============================================================


🔮 Future Enhancements

Here are some fun challenges to extend the project:

💾 Add return functionality (make books available again)

🔍 Implement search or filter by title/author

📊 Add database (SQLite/MySQL) for scalability

🧑‍💼 Add login for librarian

📨 Send email notifications for due reminders	
============================================================


❤️ Contributing

Want to improve this project? Contributions are welcome!

Fork this repository 🍴

Create a new branch

Make your changes

Push your branch and create a Pull Request

This project is meant to help students learn, so even small improvements are appreciated.


============================================================


🏁 License

This project is licensed under the MIT License — you’re free to use, modify, and share it for educational or personal purposes.	


👨‍💻 Author

Amit — Python & Flask Developer
📬 Building cool projects, one app at a time.
💡 “Every great developer once built their first simple project. Start here.”

>>>>>>> a7ed482 (Initial commit: LibraryApp project with Flask, OOP, HTML/CSS)
