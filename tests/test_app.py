# Tests for your routes go here
from playwright.sync_api import Page, expect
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
    
    
'''
GET /all_albums
'''

def test_get_all_albums(page, test_web_address):
    page.goto(f'http://{test_web_address}/all_albums')
    tag = page.locator('.test')
    expect(tag).to_contain_text('The Bends')


'''
GET /albums/4
'''

def test_get_single_album(page, test_web_address):
    page.goto(f'http://{test_web_address}/album/4')
    tag = page.locator('.test')
    ptag = page.locator('.ptest')
    expect(tag).to_contain_text('The Bends')
    expect(ptag).to_contain_text('Radiohead')
    expect(ptag).to_contain_text('1995')
  
'''
POST /albums
'''  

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
    
    
'''
POST all_albums
'''

def test_new_album(db_connection, page, test_web_address):
     page.set_default_timeout(1000)
     db_connection.seed('seeds/music_library.sql')
     page.goto(f'http://{test_web_address}/all_albums')
     page.click("text='Add new album'")
     page.fill("input[name=title]", "Hybrid Theory")
     page.fill("input[name=release_year]", '2000')
     page.fill("input[name=artist_id]", '5')

     page.click("text='add album'")
    
     tag = page.locator('.test')
     expect(tag).to_contain_text('Hybrid Theory')
    
'''
GET /artists
'''

def test_get_artists(db_connection, web_client):
    db_connection.seed('seeds/music_library.sql')
    response = web_client.get('/artists')
    
    assert response.status_code == 200
    assert response.data.decode('utf-8') == '<br>'.join([
        'Artist(1, Pixies, Rock)',
        'Artist(2, Muse, Rock)',
        'Artist(3, The Strokes, Rock)',
        'Artist(4, Radiohead, Rock)'
        ])
    
    
'''
GET /all_artists
'''

def test_get_all_arists(page, test_web_address):
    page.goto(f'http://{test_web_address}/all_artists')
    tag = page.locator('.test')
    expect(tag).to_contain_text('Radiohead')
    
    
'''
GET /arist/4
'''

def test_get_single_artist(page, test_web_address):
    page.goto(f'http://{test_web_address}/artist/4')
    tag = page.locator('.test')
    ptag = page.locator('.ptest')
    expect(tag).to_contain_text('Radiohead')
    expect(ptag).to_contain_text('Rock')
'''
POST artists
'''

def test_post_artists(db_connection, web_client):
    db_connection.seed('seeds/music_library.sql')
    response = web_client.post('/artists', data={
      'name':'Linkin Park',
      'genre':'Rock'
    })
    
    assert response.status_code == 200
    
    response = web_client.get('/artists')
    
    assert response.status_code == 200
    assert response.data.decode('utf-8') == '<br>'.join([
        'Artist(1, Pixies, Rock)',
        'Artist(2, Muse, Rock)',
        'Artist(3, The Strokes, Rock)',
        'Artist(4, Radiohead, Rock)',
        'Artist(5, Linkin Park, Rock)'
        ])
    
'''
POST all_artists
'''

def test_new_artist(db_connection, page, test_web_address):
     page.set_default_timeout(1000)
     db_connection.seed('seeds/music_library.sql')
     page.goto(f'http://{test_web_address}/all_artists')
     page.click("text='Add new artist'")
     page.fill("input[name=name]", "Linkin Park")
     page.fill("input[name=genre]", 'Rock')

     page.click("text='add artist'")
    
     tag = page.locator('.test')
     expect(tag).to_contain_text('Linkin Park')