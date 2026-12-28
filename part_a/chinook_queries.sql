-- Part A - Queries on the Chinook database (Chinook.sqlite)
-- Course: Practical Programming - Dr. Tal Alon

-- Question 1: Select all data from the Artist table (275 rows)
SELECT * FROM Artist;

-- Question 2: Show FirstName and LastName of all customers living in Canada (8 rows)
SELECT FirstName, LastName
FROM Customer
WHERE Country = 'Canada';

-- Question 3: Show album titles (Title) of the band 'Metallica' (10 rows)
SELECT Album.Title
FROM Album
JOIN Artist ON Album.ArtistId = Artist.ArtistId
WHERE Artist.Name = 'Metallica';

-- Question 4a: Show album titles containing 'dark' (2 rows)
SELECT Title
FROM Album
WHERE Title LIKE '%dark%';

-- Question 4b: Show album titles containing 'light' (8 rows)
-- Conclusion: 'light' appears more often than 'dark' (8 results vs. 2 results).
SELECT Title
FROM Album
WHERE Title LIKE '%light%';

-- Question 5: Show album title and artist name for albums containing 'dark' (2 rows)
SELECT Album.Title, Artist.Name
FROM Album
JOIN Artist ON Album.ArtistId = Artist.ArtistId
WHERE Album.Title LIKE '%dark%';

-- Question 6: Show all track names in the album 'Fear of the Dark' (12 rows)
-- Note: In Chinook.sqlite the stored title is 'Fear Of The Dark' (capital 'Of'),
-- so using LIKE finds all 12 songs case-insensitively.
SELECT Track.Name
FROM Track
JOIN Album ON Track.AlbumId = Album.AlbumId
WHERE Album.Title LIKE 'Fear of the Dark';

-- Question 7: Show the 10 longest songs of 'Iron Maiden' (album, song name, length in seconds)
SELECT Album.Title AS AlbumTitle,
       Track.Name AS TrackName,
       ROUND(Track.Milliseconds / 1000.0, 2) AS LengthSeconds
FROM Track
JOIN Album ON Track.AlbumId = Album.AlbumId
JOIN Artist ON Album.ArtistId = Artist.ArtistId
WHERE Artist.Name = 'Iron Maiden'
ORDER BY Track.Milliseconds DESC
LIMIT 10;
