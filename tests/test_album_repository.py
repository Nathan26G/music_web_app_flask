from lib.album_repository import AlbumRepository
from lib.album import Album

"""
When we call albumRepository#all
We get a list of album objects reflecting the seed data.
"""
def test_get_all_records(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/music_library.sql") # Seed our database with some test data
    repository = AlbumRepository(db_connection) # Create a new albumRepository

    albums = repository.all() # Get all albums

    # Assert on the results
    assert albums == [
        Album(1, 'Doolittle', 1989, 1),
        Album(2, 'Origin of Symmetry', 2001, 2),
        Album(3, 'Is This It', 2001, 3),
        Album(4, 'The Bends', 1995, 4),
        Album(5, 'Trompe le Monde', 1991, 1),
        Album(6, 'In Rainbows', 2007, 4),
    ]

'''
when we call albumRepository#find(album_id)
we get the album object correcsponding to the inputed id
'''
def test_one_record_when_used_find(db_connection):
    db_connection.seed("seeds/music_library.sql") # Seed our database with some test data
    repository = AlbumRepository(db_connection) # Create a new albumRepository
    
    album = repository.find(1) # Get the album with id 1
    
    assert album == Album(1, "Doolittle", 1989, 1)
    
def test_create_album(db_connection):
    db_connection.seed("seeds/music_library.sql") # Seed our database with some test data
    repository = AlbumRepository(db_connection) # Create a new albumRepository
    repository.create(Album(None, 'Hybrid Theory', 2000, 5))
    albums = repository.all() # Get all albums

    # Assert on the results
    assert albums == [
        Album(1, 'Doolittle', 1989, 1),
        Album(2, 'Origin of Symmetry', 2001, 2),
        Album(3, 'Is This It', 2001, 3),
        Album(4, 'The Bends', 1995, 4),
        Album(5, 'Trompe le Monde', 1991, 1),
        Album(6, 'In Rainbows', 2007, 4),
        Album(7, 'Hybrid Theory', 2000, 5)
    ]
    
def test_delete_album(db_connection):
    db_connection.seed("seeds/music_library.sql") # Seed our database with some test data
    repository = AlbumRepository(db_connection) # Create a new albumRepository
    
    repository.delete(1)
    albums = repository.all()
    
    assert albums ==  [
        Album(2, 'Origin of Symmetry', 2001, 2),
        Album(3, 'Is This It', 2001, 3),
        Album(4, 'The Bends', 1995, 4),
        Album(5, 'Trompe le Monde', 1991, 1),
        Album(6, 'In Rainbows', 2007, 4),
    ]