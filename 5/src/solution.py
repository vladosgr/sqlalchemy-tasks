from sqlalchemy import select

from models import Director, Movie


# BEGIN (write your solution here)
def get_movies_with_directors(session):
    rows = session.execute(
        select(Movie, Director)
        .join(Director)
        .order_by(Movie.title)
    ).all()
    return [
        (
            f"{movie.title} by {director.name}, released on {movie.release_date}, "
            f"duration: {movie.duration} min, genre: {movie.genre}, rating: {movie.rating}"
        )
        for movie, director in rows
    ]
# END
