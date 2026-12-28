from enum import nonmember

from models.models import League, Team, Match, Forum, Comment, RegisteredUser


# -------------------------
# League services
# -------------------------

def build_league_object(league_name, sport_id, nation_id):
    """
    Build a League object without saving it to the database.
    This can be tested even if the database connection is not ready.
    """
    return League.create(
        league_name=league_name,
        sport_id=sport_id,
        nation_id=nation_id
    )


def create_league(league_name, sport_id, nation_id):
    """
    Create and save a League record to the database.
    This requires the database connection and foreign key rows to exist.
    """
    league = League.create(
        league_name=league_name,
        sport_id=sport_id,
        nation_id=nation_id
    )
    league.save()
    return league


def get_league_by_id(league_id):
    """
    Get one League by its primary key.
    """
    return League.get(league_id)


def get_all_leagues():
    """
    Get all League records.
    """
    return League.all()


# -------------------------
# Team services
# -------------------------

def build_team_object(team_name, stadium_id, league_id, nation_id):
    """
    Build a Team object without saving it to the database.
    This only depends on the Team model.
    """
    return Team.create(
        team_name=team_name,
        stadium_id=stadium_id,
        league_id=league_id,
        nation_id=nation_id
    )


def create_team(team_name, stadium_id, league_id, nation_id):
    """
    Create and save a Team record to the database.
    This requires the database connection and foreign key rows to exist.
    """
    team = Team.create(
        team_name=team_name,
        stadium_id=stadium_id,
        league_id=league_id,
        nation_id=nation_id
    )
    team.save()
    return team


def get_team_by_id(team_id):
    """
    Get one Team by its primary key.
    """
    return Team.get(team_id)


def get_all_teams():
    """
    Get all Team records.
    """
    return Team.all()

# -------------------------
# Match Services
# -------------------------

def build_match_object(match_id, sport_id, stadium_id, league_id, season_id):
    return Match.create(
        match_id=match_id,
        sport_id=sport_id,
        stadium_id=stadium_id,
        league_id=league_id,
        season_id=season_id
    )

def create_match(match_id, sport_id, stadium_id, league_id, season_id, match_date):
    match = Match.create(
        match_id=match_id,
        sport_id=sport_id,
        stadium_id=stadium_id,
        league_id=league_id,
        season_id=season_id
    )


    all_matches = Match.all()
    for match in all_matches:
        if match.match_date == match_date:
            return None


    match.save()
    return match

def get_match_by_id(match_id):
    return Match.get(match_id)

def get_all_matches():
    return Match.all()


# -------------------------
# Forum / Comment services
# -------------------------

def create_post(user_id, title, content):
    """
    Business rule: only registered users can create a forum post.
    Returns None if the user_id does not belong to a registered user.
    """
    users = RegisteredUser.query(user_id=user_id)
    if not users:
        return None
    post = Forum.create(
        user_id=user_id,
        title=title,
        content=content
    )
    return post


def get_comments_for_post(forum_id):
    """
    Business rule: retrieve all comments belonging to a specific forum post.
    Returns an empty list if the post has no comments.
    """
    return Comment.query(forum_id=forum_id)