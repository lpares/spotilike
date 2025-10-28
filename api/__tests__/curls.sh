# Test the root endpoint
curl http://localhost:8000/

# Test getting all albums
curl http://localhost:8000/api/albums

# Test getting a specific album by ID
curl http://localhost:8000/api/albums/1

# Test getting songs from a specific album by ID
curl http://localhost:8000/api/albums/1/songs

# Test getting all genres
curl http://localhost:8000/api/genres

# Test getting songs from a specific artist by ID
curl http://localhost:8000/api/artists/1/songs

# Test adding a user
Invoke-WebRequest -Uri "http://localhost:8000/api/users/signup" -Method Post -Headers @{"Content-Type" = "application/json"} -Body '{"email": "test@example.com", "name": "new_user", "password": "password"}'

# Test user login
Invoke-WebRequest -Uri "http://localhost:8000/api/users/login" -Method Post -Headers @{"Content-Type" = "application/json"} -Body '{"email": "user1@example.com", "password": "password1"}'

# Test user logout
Invoke-WebRequest -Uri "http://localhost:8000/api/users/disconnect" -Method Get

# Test adding an album
Invoke-WebRequest -Uri "http://localhost:8000/api/albums" -Method Post -Headers @{"Content-Type" = "application/json"} -Body '{"title": "New Album", "artist_id": 1, "release_year": 2023}'

# Test adding a song to a specific album by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/albums/1/songs" -Method Post -Headers @{"Content-Type" = "application/json"} -Body '{"title": "New Song", "duration": 3.5}'

# Test updating an artist by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/artists/1" -Method Put -Headers @{"Content-Type" = "application/json"} -Body '{"name": "Updated Artist Name"}'

# Test updating an album by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/albums/1" -Method Put -Headers @{"Content-Type" = "application/json"} -Body '{"title": "Updated Album Title"}'

# Test updating a genre by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/genres/1" -Method Put -Headers @{"Content-Type" = "application/json"} -Body '{"name": "Updated Genre Name"}'

# Test deleting a user by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/users/1" -Method Delete

# Test deleting an album by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/albums/1" -Method Delete

# Test deleting an artist by ID
Invoke-WebRequest -Uri "http://localhost:8000/api/artists/1" -Method Delete
