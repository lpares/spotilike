from fastapi import FastAPI, Depends, HTTPException, Request, Response
from fastapi.security import OAuth2PasswordBearer
from dotenv import load_dotenv
from os import getenv
import mysql.connector

# Import des modèles ORM
from sys import path
path.append('./orm')
from albums import AlbumsORM
from artists import ArtistsORM
from genres import GenresORM
from songs import SongsORM
from users import UsersORM

# Import des classes
path.append('./classes')
from album import Album
from user import User
from artist import Artist
from genre import Genre
from song import Song

# Import des utilitaires
path.append('./utils')
from jwt_utils import JWTUtil

# Chargement des variables d'environnement
try:
    load_dotenv('.env')
    DB_USER = getenv('DB_USER')
    DB_PASSWORD = getenv('DB_PASSWORD')
    DB_HOST = getenv('DB_HOST')
    DB_PORT = getenv('DB_PORT')
    DB_NAME = getenv('DB_NAME')
except Exception as e:
    print(f"Failed to load env variables: {e}")
    raise e

# OAuth2 scheme pour la gestion des tokens
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Initialisation de l'utilitaire JWT
jwtutil = JWTUtil(secret_key="ma_cle_secrete", algorithm="HS256", access_token_expire_minutes=30)
ACCESS_TOKEN_NAME = "access_token"

# Application FastAPI
app = FastAPI()

# Connexion à la base de données
try:
    print(f"Connecting to the database...")
    conn = mysql.connector.connect(
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME
    )
    print("Successfully connected to the database")
except Exception as e:
    print(f"Error connecting to the database: {e}")
    raise e

#################### ENDPOINTS ####################

def check_if_user_token_is_valid(request: Request, jwt_util: JWTUtil = jwtutil) -> str:
    token = request.cookies.get(ACCESS_TOKEN_NAME)
    if not token:
        return None
    user_email = jwt_util.verify_token(token)
    return user_email

@app.get('/')
async def root() -> dict:
    return {"message": "Welcome to the Spotilike API!"}

# 1. GET - /api/albums : Récupère la liste de tous les albums
@app.get('/api/albums')
async def get_albums() -> list:
    albums_orm = AlbumsORM(conn)
    albums = await albums_orm.get_all()
    return albums

# 2. GET - /api/albums/:id : Récupère les détails de l'album précisé par :id
@app.get('/api/albums/{id}')
async def get_album(id:int) -> list:
    albums_orm = AlbumsORM(conn)
    album = await albums_orm.get(id)
    return album

# 3. GET - /api/albums/:id/songs : Récupère les morceaux de l'album précisé par :id
@app.get('/api/albums/{id}/songs')
async def get_songs_from_album(id:int) -> list:
    songs_orm = SongsORM(conn)
    songs = await songs_orm.get_all_from_album(id_album=id)
    return songs

# 4. GET - /api/genres : Récupère la liste de tous les genres
@app.get('/api/genres')
async def get_genres() -> list:
    genres_orm = GenresORM(conn)
    genres = await genres_orm.get_all()
    return genres

# 5. GET - /api/artists/:id/songs : Récupère la liste des morceaux de l'artiste précisé par :id
@app.get('/api/artists/{id}/songs')
async def get_song_from_artist(id:int) -> list:
    songs_orm = SongsORM(conn)
    songs = await songs_orm.get_all_from_artist(id_artist=id)
    return songs

# 6. POST - /api/users/signup : Ajout d'un utilisateur
@app.post('/api/users/signup')
async def add_util(util_infos:dict):
    # Vérifie que les informations fournies contiennent bien l'email, le nom et le mot de passe
    if not all(key in util_infos for key in ["email", "name", "password"]):
        raise HTTPException(status_code=400, detail="Missing required fields: email, name, password")

    users_orm = UsersORM(conn)
    response = await users_orm.insert(util_infos)
    return response

# 7. POST - /api/users/login : Connexion d'un utilisateur (JWT)
@app.post('/api/users/login')
async def user_login(request: Request, response: Response) -> dict:
    users_orm = UsersORM(conn)

    # Hashe le mot de passe reçu
    user_password = users_orm.hash_password(request.query_params['password'])
    
    # Vérifie la présence de l'utilisateur dans la base de données (avec le mot de passe hashé)
    user = await users_orm.get_by_mail(request.query_params['mail'], user_password)
    if not user:
        return {"code": 404, "message": "User not found"}

    # Créé un token JWT avec le mail de l'utilisateur
    token, expire = jwtutil.create_token(user.mail)

    # Stocke le token dans un cookie de la session
    response.set_cookie(
        key=ACCESS_TOKEN_NAME,
        value=token,
        httponly=True,
        max_age=jwtutil.access_token_expire_minutes * 60,  # en secondes
        expires=expire.strftime("%a, %d-%b-%Y %H:%M:%S GMT"),
        secure=True,
        samesite="Lax"
    )

    # Affiche que la connexion au compte s'est faite avec succès
    return {"code": 200, "message": "Login successful"}

# 7.1. POST - /api/users/disconnect : Déconnexion d'un utilisateur connecté (JWT)
@app.get('/api/users/disconnect')
async def user_logout(response: Response) -> dict:
    # Supprime le token de la session
    response.delete_cookie(ACCESS_TOKEN_NAME)

    # Affiche que la déconnexion du compte s'est faite avec succès
    return {"code": 200, "message": "Logout successful"}

# 8. POST - /api/albums : Ajout d'un album
@app.post('/api/albums')
async def add_album(album_infos:dict, request: Request) -> dict:
    user_email = check_if_user_token_is_valid(request)
    
    user_orm = UsersORM(conn)
    if not user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Créé une nouvelle entrée album dans la table avec les informations fournies
    album_orm = AlbumsORM(conn)
    response = await album_orm.insert(album_infos)
    return {"code": 201, "message": "Album created successfully", "data": response}

# 9. POST - /api/albums/:id/songs : Ajout d'un morceau dans l'album précisé par :id
@app.post('/api/albums/{id}/songs')
async def add_song_in_album(id:int, song_infos:dict, request: Request) -> dict:
    user_email = check_if_user_token_is_valid(request)

    user_orm = UsersORM(conn)
    if not user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Créé une nouvelle entrée morceau dans la table avec les informations fournies
    songs_orm = SongsORM(conn)
    response = await songs_orm.insert(song_infos)
    return {"code": 201, "message": "Song added successfully", "data": response}

# 10. PUT - /api/artists/:id : Modification de l'artiste précisé par :id
@app.put('/api/artists/{id}')
async def update_artiste(id:int, artist_new_infos:dict) -> dict:
    user_email = check_if_user_token_is_valid(request)

    user_orm = UsersORM(conn)
    if not await user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Met à jour l'artiste avec les infos fournies
    artists_orm = ArtistsORM(conn)
    response = await artists_orm.update(id, artist_new_infos)
    return {"code": 200, "message": "Artist updated successfully", "data": response}

# 11. PUT - /api/albums/:id : Modification de l'album précisé par :id
@app.put('/api/albums/{id}')
async def update_album(id:int, album_new_infos:dict) -> dict:
    user_email = check_if_user_token_is_valid(request)

    user_orm = UsersORM(conn)
    if not user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Met à jour l'album avec les infos fournies
    album_orm = AlbumsORM(conn)
    response = await album_orm.update(id, album_new_infos)
    return {"code": 200, "message": "Album updated successfully", "data": response}

# 12. PUT - /api/genres/:id : Modification du genre précisé par :id
@app.put('/api/genres/{id}')
async def update_genre(id:int, genre_new_infos:dict) -> dict:    
    user_email = check_if_user_token_is_valid(request)

    user_orm = UsersORM(conn)
    if not user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Vérifie si le genre existe
    genres_orm = GenresORM(conn)
    if not await genres_orm.exists(id):
        raise HTTPException(status_code=404, detail="Genre not found")

    # Met à jour le genre avec les infos fournies
    # Affiche si la mise à jour s'est bien passée ou non
    response = await genres_orm.update(id, genre_new_infos)
    return {"code": 200, "message": "Genre updated successfully", "data": response}

# 13. DELETE - /api/users/:id : Suppression d'utilisateur précisé par :id
@app.delete('/api/users/{id}')
async def delete_util(id:int) -> dict:
    user_email = check_if_user_token_is_valid(request)

    users_orm = UsersORM(conn)
    if not users_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Vérifie si l'utilisateur à supprimer existe
    if not await users_orm.exists(id):
        raise HTTPException(status_code=404, detail="User not found")

    # Supprime l'entrée avec l'identifiant fourni
    response = await users_orm.delete(id)
    return {"code": 200, "message": "User deleted successfully", "data": response}

# 14. DELETE - /api/albums/:id : Suppression de l'album précisé par :id
@app.delete('/api/albums/{id}')
async def delete_album(id:int) -> dict:
    user_email = check_if_user_token_is_valid(request)

    user_orm = UsersORM(conn)
    if not await user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Vérifie si l'album à supprimer existe
    album_orm = AlbumsORM(conn)
    if not await album_orm.exists(id):
        raise HTTPException(status_code=404, detail="Album not found")

    # Supprime l'entrée avec l'identifiant fourni
    album_orm = AlbumsORM(conn)
    response = await album_orm.delete(id)
    return {"code": 200, "message": "Album deleted successfully", "data": response}

# 15. DELETE - /api/artists/:id : Suppression de l'artiste précisé par :id
@app.delete('/api/artists/{id}')
async def delete_artiste(id:int) -> dict:
    user_email = check_if_user_token_is_valid(request)

    user_orm = UsersORM(conn)
    if not await user_orm.is_admin(user_email):
        raise HTTPException(status_code=403, detail="Forbidden: Admins only")

    # Vérifie si l'artiste à supprimer existe
    artists_orm = ArtistsORM(conn)
    if not await artists_orm.exists(id):
        raise HTTPException(status_code=404, detail="Artist not found")

    # Supprime l'entrée avec l'identifiant fourni
    response = await artists_orm.delete(id)
    return {"code": 200, "message": "Artist deleted successfully", "data": response}