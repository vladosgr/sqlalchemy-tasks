from sqlalchemy import select

from models import Movie


# BEGIN (write your solution here)
def _format_movie(movie):
    return (
        f"{movie.title} by {movie.director}, released on {movie.release_date}, "
        f"duration: {movie.duration} min, genre: {movie.genre}, rating: {movie.rating}"
    )


def get_all_movies(session):
    movies = session.scalars(select(Movie).order_by(Movie.title)).all()
    return [_format_movie(movie) for movie in movies]


def get_movies_by_director(session, director_name):
    movies = session.scalars(
        select(Movie)
        .where(Movie.director == director_name)
        .order_by(Movie.release_date)
    ).all()
    return [_format_movie(movie) for movie in movies]


def get_top_rated_movies(session, n):
    movies = session.scalars(
        select(Movie).order_by(Movie.rating.desc()).limit(n)
    ).all()
    return [_format_movie(movie) for movie in movies]
# END
