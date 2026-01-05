import os
from flask import Flask, request
from lib.database_connection import get_flask_database_connection
from lib.book_repository import BookRepository
from lib.book import Book

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

# == Example Code Below ==

# GET /emoji
# Returns a emojiy face
# Try it:
#   ; curl http://127.0.0.1:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    return ":)"
  
@app.route('/', methods=['GET'])
def root_page():
    return 'this is the root page, add onto the url using "/" for more sub pages'      
      
@app.route('/books_list', methods=['GET'])
def get_books_list():
    connection = get_flask_database_connection(app)
    repository = BookRepository(connection)
    return "<br>".join([
        str(book) for book in repository.all()
    ])
  
  
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    message = request.form['message']
    
    return f'Thanks {name}, you sent this message: "{message}"'
  

@app.route('/wave', methods=['GET'])
def wave():
    name = request.args['name']
    
    return f'I am waving at {name}'
  
  
@app.route('/count_vowels', methods=['POST'])
def count_vowels():
    vowels = 'aoieu'
    text = request.form['text']
    vowel_count = 0
    for letter in text:
        if letter in vowels:
            vowel_count += 1
    return f'There are {vowel_count} vowels in "{text}"'
  
@app.route('/sort-names', methods=['POST'])
def sort_names():
    names = request.form['names']
    names = names.split(',')
    names.sort()
    return ','.join(names)

@app.route('/names', methods=['GET'])
def list_names():
    add = request.args['add']
    names = 'Julia,Alice,Karim,'+add
    names = names.split(',')
    return ', '.join(names)


# This imports some more example routes for you to see how they work
# You can delete these lines if you don't need them.
from example_routes import apply_example_routes
apply_example_routes(app)

# == End Example Code ==

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))

