-- 1
SELECT * FROM Artist;

-- 2
SELECT FirstName, LastName FROM Customer WHERE Country = 'Canada';

-- 3
SELECT Album.Title
FROM Album
JOIN Artist ON Album.ArtistId = Artist.ArtistId
WHERE Artist.Name = 'Metallica';

-- 4
SELECT Title FROM Album WHERE Title LIKE '%dark%';

SELECT Title FROM Album WHERE Title LIKE '%light%';

-- 5
SELECT Album.Title, Artist.Name
FROM Album
JOIN Artist ON Album.ArtistId = Artist.ArtistId
WHERE Album.Title LIKE '%dark%';

-- 6
SELECT Track.Name
FROM Track
JOIN Album ON Track.AlbumId = Album.AlbumId
WHERE Album.Title = 'Fear Of The Dark';

-- 7
SELECT Album.Title, Track.Name, Track.Milliseconds / 1000 AS Seconds
FROM Track
JOIN Album ON Track.AlbumId = Album.AlbumId
JOIN Artist ON Album.ArtistId = Artist.ArtistId
WHERE Artist.Name = 'Iron Maiden'
ORDER BY Track.Milliseconds DESC
LIMIT 10;
