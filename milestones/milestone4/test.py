from models.models import Player, Team


# Existing database data that we did using schema.sql and inserts.sql:
# player: ('Lucas', 'Bennett', '1997-07-22', 88, 2, 1, 2, 1)
# team: (1, 'Manchester United', 1, 1, 1)


class PlayerService:
    @staticmethod
    def find_player_by_name(first_name, last_name):
        return Player.query(first_name=first_name, last_name=last_name)

    @staticmethod
    def change_jersey_number(player_id, new_number):
        player = Player.get(player_id)
        player.jersey_num = new_number
        player.save()
        return player
    @staticmethod
    def find_player_by_name(first_name, last_name):
        return Player.query(first_name=first_name, last_name=last_name)

    @staticmethod
    def get_player_details_by_name(first_name, last_name):
        players = Player.query(first_name=first_name, last_name=last_name)

        if not players:
            return None

        player = players[0]

        return {
            "first_name": player.first_name,
            "last_name": player.last_name,
            "jersey_num": player.jersey_num,
            "date_of_birth": player.date_of_birth
        }

class TeamService:
    @staticmethod
    def get_team_by_id(team_id):
        return Team.get(team_id)

    @staticmethod
    def find_team_by_name(team_name):
        return Team.query(team_name=team_name)

    @staticmethod
    def rename_team(team_id, new_name):
        team = Team.get(team_id)
        team.team_name = new_name
        team.save()
        return team


def print_section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def show_model(label, obj):
    print(label)
    print(obj.__dict__)


def main():
    print_section("1. Model creation from database records")

    teams = TeamService.find_team_by_name("Manchester United")
    players = PlayerService.find_player_by_name("Lucas", "Bennett")

    if not teams:
        print("FAIL: Manchester United team not found")
        return

    if not players:
        print("FAIL: Lucas Bennett player not found")
        return

    team = teams[0]
    player = players[0]

    show_model("Team model instance:", team)
    show_model("Player model instance:", player)

    team_id = getattr(team, Team.primary_key())
    player_id = getattr(player, Player.primary_key())

    print("Team primary key:", team_id)
    print("Player primary key:", player_id)

    print_section("2. Service method usage: get jersey number and date of birth by player name")

    bennett_players = PlayerService.find_player_by_name("Lucas", "Bennett")

    if not bennett_players:
        print("FAIL: Could not find Lucas Bennett")
        return

    bennett = bennett_players[0]

    print("Player found using name:")
    print("First name:", bennett.first_name)
    print("Last name:", bennett.last_name)
    print("Jersey number:", bennett.jersey_num)
    print("Date of birth:", bennett.date_of_birth)


    print_section("3. Database update without raw SQL")

    updated_player = PlayerService.change_jersey_number(
        player_id=player_id,
        new_number=99
    )

    show_model("Updated player jersey number to 99:", updated_player)

    updated_team = TeamService.rename_team(
        team_id=team_id,
        new_name="Manchester United Demo"
    )

    show_model("Updated team name:", updated_team)


    print_section("4. Verify database changes without raw SQL")

    verified_player = Player.get(player_id)
    verified_team = Team.get(team_id)

    show_model("Verified player from database:", verified_player)
    show_model("Verified team from database:", verified_team)


    print_section("5. Restore original database values")

    restored_player = PlayerService.change_jersey_number(
        player_id=player_id,
        new_number=88
    )

    restored_team = TeamService.rename_team(
        team_id=team_id,
        new_name="Manchester United"
    )

    show_model("Restored player:", restored_player)
    show_model("Restored team:", restored_team)

    print_section("Demo complete")
    print("This demo showed model creation, service method usage, and database interaction without writing raw SQL.")


if __name__ == "__main__":
    main()