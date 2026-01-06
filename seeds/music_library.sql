-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.

-- First, we must delete (drop) all our tables
DROP TABLE IF EXISTS artists;
DROP SEQUENCE IF EXISTS artists_id_seq;
DROP TABLE IF EXISTS albums;
DROP SEQUENCE IF EXISTS albums_id_seq;

CREATE SEQUENCE IF NOT EXISTS artists_id_seq;
CREATE TABLE artists (
    id SERIAL PRIMARY KEY,
    name text,
    genre text
);

INSERT INTO artists (name, genre) VALUES ('Pixies', 'Rock');
INSERT INTO artists (name, genre) VALUES ('Muse', 'Rock');
INSERT INTO artists (name, genre) VALUES ('The Strokes', 'Rock');
INSERT INTO artists (name, genre) VALUES ('Radiohead', 'Rock');

CREATE SEQUENCE IF NOT EXISTS albums_id_seq;
CREATE TABLE albums (
    id SERIAL PRIMARY KEY,
    title text,
    release_year int,
    artist_id int
);

-- Finally, we add any records that are needed for the tests to run

INSERT INTO albums (title, release_year, artist_id) VALUES ('Doolittle', 1989, 1);
INSERT INTO albums (title, release_year, artist_id) VALUES ('Origin of Symmetry', 2001, 2);
INSERT INTO albums (title, release_year, artist_id) VALUES ('Is This It', 2001, 3);
INSERT INTO albums (title, release_year, artist_id) VALUES ('The Bends', 1995, 4);
INSERT INTO albums (title, release_year, artist_id) VALUES ('Trompe le Monde', 1991, 1);
INSERT INTO albums (title, release_year, artist_id) VALUES ('In Rainbows', 2007, 4);
