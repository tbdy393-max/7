-- 1
SELECT Artist.Name, COUNT(*) AS Albums
FROM Album
JOIN Artist ON Album.ArtistId = Artist.ArtistId
GROUP BY Artist.ArtistId
ORDER BY Albums DESC
LIMIT 10;

-- 2
SELECT Artist.Name, COUNT(*) AS Tracks
FROM Track
JOIN Album ON Track.AlbumId = Album.AlbumId
JOIN Artist ON Album.ArtistId = Artist.ArtistId
GROUP BY Artist.ArtistId
ORDER BY Tracks DESC
LIMIT 5;

-- 3
SELECT Country, COUNT(*) AS Customers
FROM Customer
GROUP BY Country
HAVING COUNT(*) >= 4
ORDER BY Customers DESC;
