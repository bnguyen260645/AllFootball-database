# models.py
#
# This file is where you define your ORM models. Models represent tables in the database,
# and each instance of a model corresponds to a row in that table.
#
# Models should inherit from the `Base` class, which provides methods for interacting with the database,
# such as saving records, querying, and deleting.
#
# In this file, you will:
#   - Define your own models, from your database schema in this project, by subclassing the `Base` class.
#   - Use `Column` objects to define columns and their types (e.g., `Integer`, `String`).
#   - Add attributes to each model class to represent columns in the corresponding database table.
#   - Define additional methods in the models as necessary for specific functionality (e.g., custom queries,
#     business logic, etc.).
#
#
# Students should implement their own models, specifying the columns using `Column` and selecting the appropriate
# `types` for each column, such as `Integer`, `String`, `Boolean`, etc.
#

from orm.columns import Column
from orm.datatypes import Integer, String, Float, Boolean, Date, Blob
from orm.base import Base
from datetime import date
from orm.relations import Relation

class Artist(Base):
    # match exactly the name of your table (case-sensitive)
    __name__ = "Artist"

    # properties they need to match exactly the names of your
    # attributes in this table

    artist_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    publisher = "Jose"

    def __repr__(self):
        return f"Artist(artist_id: {self.artist_id}, name: {self.name})"

class Album(Base):
    __name__ = "Album"
    album_id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    year_released = Column(Integer, nullable=False)

    def __repr__(self):
        #testing to_sql()
        #return self.album_id.to_sql()

        #testing validate_type()
        #return "True" if self.album_id.validate_type() else "False"

        #testing to_dict()
        #return str(self.album_id.to_dict())

        #testing get_constraint()
        #return self.album_id.get_constraints()

        #testing is_foreign_key
        return str(self.album_id.is_foreign_key())




    # derived attribute
    @property
    def age(self):
        return date.today().year - self.year_released


    #def __repr__(self):
        #return f"Album(album_id: {self.album_id}, title: {self.title}, year_released: {self.year_released})"

class Track(Base):
    __name__ = "Track"

    track_id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    album_id = Column(Integer, nullable=False, foreign_key=True)
    artist_id = Column(Integer, nullable=False, foreign_key=True)
    genre_id = Column(Integer, nullable=False, foreign_key=True)

    album_object = Relation(model_name='Album',
                            foreign_key='album_id',
                            backreference='track',
                            lazy=False)
    artist_object = Relation(model_name='Artist',
                             foreign_key='artist_id',
                             backreference='artist',
                             lazy=True)


class Team(Base):
    __name__ = "Team"
    team_name = Column(String, nullable=False)

    team_id = Column(Integer, primary_key=True, auto_increment=True)
    stadium_id = Column(Integer, nullable=False, foreign_key="Stadium(stadium_id)", on_delete="CASCADE", on_update="CASCADE")
    league_id = Column(Integer, nullable=False, foreign_key="League(league_id)", on_delete="CASCADE", on_update="CASCADE")
    nation_id = Column(Integer, nullable=False, foreign_key="Nation(nation_id)", on_delete="CASCADE", on_update="CASCADE")

    stadium_object = Relation(model_name="Stadium",
                                foreign_key="stadium_id",
                                backreference="stadium",
                                lazy=True)

    league_object = Relation(model_name="League",
                              foreign_key="league_id",
                              backreference="league",
                              lazy=True)

    nation_object = Relation(model_name="Nation",
                             foreign_key="nation_id",
                             backreference="nation",
                             lazy=True)

    def __repr__(self):
        return (
            f"Team(team_id: {self.team_id}, "
            f"team_name: {self.team_name}, "
            f"stadium_id: {self.stadium_id}, "
            f"league_id: {self.league_id}, "
            f"nation_id: {self.nation_id})"
        )

class League(Base):
    __name__ = "League"

    league_id = Column(Integer, primary_key=True, auto_increment=True)
    league_name = Column(String, nullable=False)
    sport_id = Column(
        Integer,
        nullable=False,
        foreign_key="Sport(sport_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    nation_id = Column(
        Integer,
        nullable=False,
        foreign_key="Nation(nation_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )

    sport_object = Relation(model_name="Sport",
                            foreign_key="sport_id",
                            backreference="sport",
                            lazy=True)

    nation_object = Relation(model_name="Nation",
                             foreign_key="nation_id",
                             backreference="nation",
                             lazy=True)

    def __repr__(self):
        return (
            f"League(league_id: {self.__dict__.get('league_id', None)}, "
            f"league_name: {self.league_name}, "
            f"sport_id: {self.sport_id}, "
            f"nation_id: {self.nation_id})"
        )

class Season(Base):
    __name__ = "Season"

    season_id = Column(Integer, primary_key=True, auto_increment=True)
    season_year = Column(String, nullable=False)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    league_id = Column(
        Integer,
        nullable=False,
        foreign_key="League(league_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )

    league_object = Relation(model_name="League",
                             foreign_key="league_id",
                             backreference="league",
                             lazy=True)

    def __repr__(self):
        return (
            f"Season(season_id: {self.season_id}, "
            f"season_year: {self.season_year}, "
            f"start_date: {self.start_date}, "
            f"end_date: {self.end_date}, "
            f"league_id: {self.league_id})"
        )

class RegisteredUser(Base):
    __name__ = "Registered User"

    user_id = Column(
        Integer,
        primary_key=True,
        auto_increment=True,
        foreign_key="User(user_id)",
        on_delete="NO ACTION",
        on_update="CASCADE"
    )
    date_joined = Column(Date, nullable=True)

    user_object = Relation(model_name="User",
                           foreign_key="user_id",
                           backreference="user",
                           lazy=True)

    def __repr__(self):
        return f"RegisteredUser(user_id: {self.user_id}, date_joined: {self.date_joined})"


class Match(Base):
    __name__ = "Match"

    match_id = Column(Integer, primary_key=True, auto_increment=True)

    match_date = Column(Date, nullable=True)
    
    sport_id = Column(
        Integer,
        nullable=False,
        foreign_key="Sport(sport_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    stadium_id = Column(
        Integer,
        nullable=False,
        foreign_key="Stadium(stadium_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    league_id = Column(
        Integer,
        nullable=False,
        foreign_key="League(league_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    season_id = Column(
        Integer,
        nullable=False,
        foreign_key="Season(season_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )

    sport_object = Relation(model_name="Sport",
                            foreign_key="sport_id",
                            backreference="sport",
                            lazy=True)

    stadium_object = Relation(model_name="Stadium",
                              foreign_key="stadium_id",
                              backreference="stadium",
                              lazy=True)

    league_object = Relation(model_name="League",
                             foreign_key="league_id",
                             backreference="league",
                             lazy=True)

    season_object = Relation(model_name="Season",
                             foreign_key="season_id",
                             backreference="season",
                             lazy=True)

    def __repr__(self):
        return (
            f"Match(match_id: {self.match_id}, "
            f"sport_id: {self.sport_id}, "
            f"stadium_id: {self.stadium_id}, "
            f"league_id: {self.league_id}, "
            f"season_id: {self.season_id})"
        )

class Player(Base):
    __name__ = "Player"

    player_id = Column(Integer, primary_key=True, auto_increment=True)

    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    date_of_birth = Column(Date, nullable=True)

    jersey_num = Column(Integer, nullable=True)

    position_id = Column(
        Integer,
        nullable=True,
        foreign_key="Position(position_id)",
        on_delete="NO ACTION",
        on_update="NO ACTION"
    )

    nation_id = Column(Integer, foreign_key="Nation(nation_id)", nullable=False)
    person_id = Column(Integer, foreign_key="Person(person_id)", nullable=False)
    sport_id = Column(Integer, foreign_key="Sport(sport_id)", nullable=False)

    position_object = Relation(model_name="Position",
                               foreign_key="position_id",
                               backreference="position",
                               lazy=True)

    nation_object = Relation(model_name="Nation",
                             foreign_key="nation_id",
                             backreference="nation",
                             lazy=True)

    person_object = Relation(model_name="Person",
                             foreign_key="person_id",
                             backreference="person",
                             lazy=True)

    sport_object = Relation(model_name="Sport",
                            foreign_key="sport_id",
                            backreference="sport",
                            lazy=True)

    def __repr__(self):
        return (
            f"Player(player_id: {self.player_id}, "
            f"first_name: {self.first_name}, "
            f"last_name: {self.last_name}, "
            f"date_of_birth: {self.date_of_birth}, "
            f"jersey_num: {self.jersey_num}, "
            f"position_id: {self.position_id}, "
            f"nation_id: {self.nation_id}, "
            f"person_id: {self.person_id}, "
            f"sport_id: {self.sport_id})"
        )


class Forum(Base):
    __name__ = "Forum"

    forum_id = Column(Integer, primary_key=True, auto_increment=True)
    user_id = Column(
        Integer,
        nullable=False,
        foreign_key="Registered User(user_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    title = Column(String, nullable=False)
    content = Column(String, nullable=True)
    created_at = Column(String, nullable=True)

    user_object = Relation(model_name="Registered User",
                           foreign_key="user_id",
                           backreference="user",
                           lazy=True)

    def __repr__(self):
        return (
            f"Forum(forum_id: {self.forum_id}, "
            f"user_id: {self.user_id}, "
            f"title: {self.title}, "
            f"content: {self.content}, "
            f"created_at: {self.created_at})"
        )


class Comment(Base):
    __name__ = "Comments"

    comment_id = Column(Integer, primary_key=True, auto_increment=True)
    forum_id = Column(
        Integer,
        nullable=False,
        foreign_key="Forum(forum_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    user_id = Column(
        Integer,
        nullable=False,
        foreign_key="Registered User(user_id)",
        on_delete="CASCADE",
        on_update="CASCADE"
    )
    content = Column(String, nullable=False)
    created_at = Column(Date, nullable=True)

    forum_object = Relation(model_name="Forum",
                            foreign_key="forum_id",
                            backreference="forum",
                            lazy=True)

    user_object = Relation(model_name="Registered User",
                           foreign_key="user_id",
                           backreference="user",
                           lazy=True)

    def __repr__(self):
        return (
            f"Comment(comment_id: {self.comment_id}, "
            f"forum_id: {self.forum_id}, "
            f"user_id: {self.user_id}, "
            f"content: {self.content}, "
            f"created_at: {self.created_at})"
        )
