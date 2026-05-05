from models.models import Team, Player



EXISTING_NATION_ID = 1
EXISTING_STADIUM_ID = 1
EXISTING_LEAGUE_ID = 1
EXISTING_POSITION_ID = 1
EXISTING_PERSON_ID = 1
EXISTING_SPORT_ID = 1


def check(label, condition):
    print(("PASS: " if condition else "FAIL: ") + label)


print("\n--- Testing Team.create() ---")

team = Team.create(
    team_name="Test Team",
    nation_id=EXISTING_NATION_ID,
    stadium_id=EXISTING_STADIUM_ID,
    league_id=EXISTING_LEAGUE_ID
)

print("Created team:", team.__dict__)

team_pk = Team.primary_key()
team_id = getattr(team, team_pk)

check("Team.create() assigned primary key", team_id is not None)


print("\n--- Testing Team.get() ---")

found_team = Team.get(team_id)
print("Found team:", found_team.__dict__)

check("Team.get() returned Team object", isinstance(found_team, Team))
check("Team.get() returned correct team", getattr(found_team, team_pk) == team_id)


print("\n--- Testing Team.save() update ---")

found_team.team_name = "Updated Test Team"
found_team.save()

updated_team = Team.get(team_id)
print("Updated team:", updated_team.__dict__)

check("Team.save() updated team_name", updated_team.team_name == "Updated Test Team")


print("\n--- Testing Team.query() ---")

team_results = Team.query(team_name="Updated Test Team")
print("Team query results:", [team.__dict__ for team in team_results])

check("Team.query() returned results", len(team_results) > 0)


print("\n--- Testing Player.create() ---")

player = Player.create(
    first_name="Test",
    last_name="Player",
    date_of_birth="2000-01-01",
    jersey_num=99,
    position_id=EXISTING_POSITION_ID,
    nation_id=EXISTING_NATION_ID,
    person_id=EXISTING_PERSON_ID,
    sport_id=EXISTING_SPORT_ID
)

print("Created player:", player.__dict__)

player_pk = Player.primary_key()
player_id = getattr(player, player_pk)

check("Player.create() assigned primary key", player_id is not None)


print("\n--- Testing Player.get() ---")

found_player = Player.get(player_id)
print("Found player:", found_player.__dict__)

check("Player.get() returned Player object", isinstance(found_player, Player))
check("Player.get() returned correct player", getattr(found_player, player_pk) == player_id)


print("\n--- Testing Player.save() update ---")

found_player.first_name = "Updated"
found_player.save()

updated_player = Player.get(player_id)
print("Updated player:", updated_player.__dict__)

check("Player.save() updated first_name", updated_player.first_name == "Updated")


print("\n--- Testing Player.query() ---")

player_results = Player.query(first_name="Updated")
print("Player query results:", [player.__dict__ for player in player_results])

check("Player.query() returned results", len(player_results) > 0)


print("\n--- Testing delete cleanup ---")

Player.delete(player_id)
Team.delete(team_id)

print("Deleted player id:", player_id)
print("Deleted team id:", team_id)

print("\n--- Done testing Player and Team ---")