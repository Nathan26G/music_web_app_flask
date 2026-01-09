import os
from flask import Flask, request, redirect, render_template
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

@app.route('/all_albums', methods=['GET'])
def get_all_albums():
  connection = get_flask_database_connection(app)
  repoistory = AlbumRepository(connection)
  albums = repoistory.all()
  return render_template('all_albums.html', albums = albums)

@app.route('/album/<id>', methods=['GET'])
def get_single_album(id):
  connection = get_flask_database_connection(app)
  album_repoistory = AlbumRepository(connection)
  artist_repository = ArtistRepository(connection)
  album = album_repoistory.find(id)
  artist = artist_repository.find(album.artist_id)
  return render_template('album.html', album = album, artist = artist)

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
  
@app.route('/all_artists', methods=['GET'])
def get_all_artists():
  connection = get_flask_database_connection(app)
  repoistory = ArtistRepository(connection)
  artists = repoistory.all()
  return render_template('all_artists.html', artists = artists)


@app.route('/artist/<id>', methods=['GET'])
def get_single_artist(id):
  connection = get_flask_database_connection(app)
  artist_repository = ArtistRepository(connection)
  artist = artist_repository.find(id)
  return render_template('artist.html', artist = artist)
  
@app.route('/artists', methods=['POST'])
def post_artist():
    connection = get_flask_database_connection(app)
    repository = ArtistRepository(connection)
    artist = Artist(None, request.form['name'], request.form['genre'])
    artist = repository.create(artist)
    return''
  
@app.route('/all_albums/new_album', methods = ['GET'])
def get_new_album():
    return render_template('new_album.html')


@app.route('/all_albums', methods=['POST'])
def post_all_albums():
  connection = get_flask_database_connection(app)
  repoistory = AlbumRepository(connection)
  album = Album(None, request.form['title'], request.form['release_year'], request.form['artist_id'])
  album = repoistory.create(album)
  return redirect('/all_albums')

@app.route('/all_artists/new_artist', methods = ['GET'])
def get_new_artist():
    return render_template('new_artist.html')
  
@app.route('/all_artists', methods=['POST'])
def post_all_artists():
  connection = get_flask_database_connection(app)
  repoistory = ArtistRepository(connection)
  album = Artist(None, request.form['name'], request.form['genre'])
  album = repoistory.create(album)
  return redirect('/all_artists')
# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
