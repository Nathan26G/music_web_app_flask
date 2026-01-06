import os
from flask import Flask, request
from lib.database_connection import get_flask_database_connection
from lib.album_repository import AlbumRepository
from lib.album import Album
from lib.artist import Artist
from lib.artist_repository import ArtistRepository


# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

@app.route('/albums', methods=['GET'])
def get_albums():
  connection = get_flask_database_connection(app)
  repoistory = AlbumRepository(connection)
  return '<br>'.join([
    str(album) for album in repoistory.all()
  ])
  
@app.route('/albums', methods=['POST'])
def post_albums():
  connection = get_flask_database_connection(app)
  repoistory = AlbumRepository(connection)
  album = Album(None, request.form['title'], request.form['release_year'], request.form['artist_id'])
  album = repoistory.create(album)
  return ''

@app.route('/artists', methods=['GET'])
def get_artists():
  connection = get_flask_database_connection(app)
  repository = ArtistRepository(connection)
  return '<br>'.join([
    str(artist) for artist in repository.all()
  ])
  
  
@app.route('/artists', methods=['POST'])
def post_artist():
    connection = get_flask_database_connection(app)
    repository = ArtistRepository(connection)
    artist = Artist(None, request.form['name'], request.form['genre'])
    artist = repository.create(artist)
    return''
  
# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))

