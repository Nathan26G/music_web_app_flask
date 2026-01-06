# Tests for your routes go here

'''
GET /albums
'''

def test_get_albums(db_connection, web_client):
    db_connection.seed('seeds/music_library.sql')
    response = web_client.get('/albums')
    
    assert response.status_code == 200
    assert response.data.decode('utf-8') == '<br>'.join([
        "Album(1, Doolittle, 1989, 1)",
        "Album(2, Origin of Symmetry, 2001, 2)",
        "Album(3, Is This It, 2001, 3)",
        "Album(4, The Bends, 1995, 4)",
        "Album(5, Trompe le Monde, 1991, 1)",
        "Album(6, In Rainbows, 2007, 4)"
        ])
  
def test_post_albums(db_connection, web_client):
    db_connection.seed('seeds/music_library.sql')
    response = web_client.post('/albums', data={
      'title':'Hybrid Theory',
      'release_year':2000,
      'artist_id':5
    })
    
    assert response.status_code == 200
    
    response = web_client.get('/albums')
    
    assert response.status_code == 200
    assert response.data.decode('utf-8') == '<br>'.join([
        "Album(1, Doolittle, 1989, 1)",
        "Album(2, Origin of Symmetry, 2001, 2)",
        "Album(3, Is This It, 2001, 3)",
        "Album(4, The Bends, 1995, 4)",
        "Album(5, Trompe le Monde, 1991, 1)",
        "Album(6, In Rainbows, 2007, 4)",
        "Album(7, Hybrid Theory, 2000, 5)"
        ])