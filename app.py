 # We will learn the OOP - Also we will see how the Parent Class and Child Class works and How inheritance works in Python Flask Application
 
from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# --------------------- BOOK CLASSES / Parent Class & Child Classes ---------------------
class Book:
    # adding the constructor which will be for the Parent Class and will be inherited by the Child Classes
    def __init__(self, title, author, genre, cover_image):
        self.title = title
        self.author = author
        self.genre = genre
        self.cover_image = cover_image

class HistoryBook(Book):   # Adding the Child Class
    def __init__(self, title, author, cover_image):
        super().__init__(title, author, 'History', cover_image) # Calling the Parent Class Constructor with super()

class Magazine(Book):
    def __init__(self, title, author, cover_image):
        super().__init__(title, author, 'Magazine', cover_image)

class PoliticsBook(Book):
    def __init__(self, title, author, cover_image):
        super().__init__(title, author, 'Politics', cover_image)

class StoryBook(Book):
    def __init__(self, title, author, cover_image):
        super().__init__(title, author, 'Story', cover_image)

# --------------------- BOOK DATA ---------------------
books = [
    # History Books
    HistoryBook("History of the World", "Aravind", "History_1.jpeg"),
    HistoryBook("The Rise and Fall of Empires", "Jane Smith", "History_2.jpeg"),
    HistoryBook("World War II: A New History", "Alice Johnson", "History_3.jpeg"),
    HistoryBook("Ancient Civilizations", "Bob Brown", "History_4.jpeg"),

    # Magazines
    Magazine("Time Magazine", "Kamal Hasan", "Magazine1.jpeg"),
    Magazine("National Geographic", "Vicky Kaushal", "magazine2.jpeg"),
    Magazine("The Economist", "Sonam Kapoor", "magazine3.jpeg"),
    Magazine("Forbes", "Aishwariya", "magazine4.jpeg"),

    # Politics
    PoliticsBook("Politics 101", "Kapil Sibball", "politics1.jpeg"),
    PoliticsBook("The Art of Political War", "Emma Wilson", "politics2.jpeg"),
    PoliticsBook("Understanding Political Science", "Liam Black", "politics3.jpeg"),
    PoliticsBook("The Politics of Democracy", "Indira Gandhi", "politics4.jpeg"),

    # Story Books
    StoryBook("A Tale of Two Cities", "Charles Dickens", "JamesGiantPeach_Story_book.jpeg"),
    StoryBook("Fairy Tales", "Various Authors", "Fairy_StoryBook.jpeg"),
    StoryBook("The Little Prince", "Antoine de Saint-Exupéry", "TheLittle_Story_Book.jpeg"),
    StoryBook("Mind Your Monster", "John Appleseed", "MindYourMonster_Story_Book.jpeg")
]

DATA_FILE = 'data.json' # JSON file to store rental data

# --------------------- HELPER FUNCTIONS ---------------------
def load_rentals():
    """Load rentals safely from JSON file."""
    rentals = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            for line in f:  # Read line by line with for loop
                line = line.strip() # Remove line breaks and extra spaces
                if not line:
                    continue        # using continue to skip empty lines
                try:
                    rentals.append(json.loads(line))
                except json.JSONDecodeError:  # If JSON is invalid, skip that line
                    continue
    return rentals  # ruturn the rentals list

# --------------------- ROUTES ---------------------
@app.route('/')
def index():
    rentals = load_rentals()
    rented_titles = {r["title"] for r in rentals}  # set of rented book titles

    # Filter out rented books
    available_books = [book for book in books if book.title not in rented_titles]

    # Group books by genre
    categorized_books = {
        'History': [],
        'Magazine': [],
        'Politics': [],
        'Story': []
    }

    for book in available_books:
        categorized_books[book.genre].append(book)

    return render_template('index.html', categorized_books=categorized_books)


@app.route('/rent', methods=['POST'])
def rent():
    data = request.form
    rented_book = {
        "title": data['title'],
        "renter": data['renter'],
        "duration": data['duration']
    }

    # Save to JSON file
    with open(DATA_FILE, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rented_book) + '\n')

    return redirect(url_for('index'))

# --------------------- VIEW RENTALS ---------------------
@app.route('/view_rentals')     # Rendering the rentals.html file
def view_rentals():     # View the rented books
    rentals = load_rentals()        # Load the rentals from the JSON file
    # Add cover images for each rental
    for rental in rentals:      # using for loop to iterate through the rentals
        for book in books:
            if book.title == rental["title"]:
                rental["cover_image"] = book.cover_image
                break
    return render_template('rentals.html', rentals=rentals)     # returns us the rentals.html file with the rentals data

# --------------------- RUN THE APP ---------------------
if __name__ == '__main__':
    app.run(debug=True)
