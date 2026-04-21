USE AllFootball;

-- -----------------------------------------------------
-- Sport
-- -----------------------------------------------------
INSERT INTO `sport` (`sport_id`, `sport_name`) VALUES
(1, 'Soccer');

-- -----------------------------------------------------
-- Nation
-- -----------------------------------------------------
INSERT INTO `nation` (`nation_id`, `nation_name`, `continent`) VALUES
(1, 'England', 'Europe'),
(2, 'Spain', 'Europe'),
(3, 'Germany', 'Europe'),
(4, 'Italy', 'Europe'),
(5, 'France', 'Europe'),
(6, 'United States of America', 'North America');

-- -----------------------------------------------------
-- League
-- -----------------------------------------------------
INSERT INTO `league` (`league_id`, `league_name`, `sport_id`, `nation_id`) VALUES
(1, 'Premier League', 1, 1),
(2, 'La Liga', 1, 2),
(3, 'Bundesliga', 1, 3),
(4, 'Serie A', 1, 4),
(5, 'Ligue 1', 1, 5);

-- -----------------------------------------------------
-- Season
-- -----------------------------------------------------
INSERT INTO `Season` (`season_id`, `season_year`, `start_date`, `end_date`, `league_id`) VALUES
(1, '2020-2021', '2020-09-12', '2021-05-23', 1),
(2, '2021-2022', '2021-08-13', '2022-05-22', 1),
(3, '2022-2023', '2022-08-05', '2023-05-28', 1),
(4, '2023-2024', '2023-08-11', '2024-05-19', 1),
(5, '2024-2025', '2024-08-16', '2025-05-25', 1);

-- -----------------------------------------------------
-- Person
-- -----------------------------------------------------
INSERT INTO Person (person_name, person_birthday) VALUES
('Ethan Carter', '1998-03-14'),
('Lucas Bennett', '1997-07-22'),
('Mason Brooks', '1999-11-08'),
('Noah Griffin', '2000-01-19'),
('Aiden Ross', '1996-09-30'),
('Sophia Turner', '2001-06-15'),
('Olivia Parker', '2000-04-11'),
('Liam Foster', '1995-12-01'),
('Daniel Moore', '1985-02-18'),
('Ryan Cooper', '1988-07-03'),
('Jason Reed', '1983-10-29'),
('Emma Collins', '1992-05-20'),
('Jacob Hayes', '1990-09-09'),
('Mia Sanders', '1994-12-12');

-- -----------------------------------------------------
-- Position
-- -----------------------------------------------------
INSERT INTO Position (position_name) VALUES
('Quarterback'),
('Wide Receiver'),
('Running Back'),
('Linebacker'),
('Cornerback'),
('Tight End');

-- -----------------------------------------------------
-- Player
-- -----------------------------------------------------
INSERT INTO Player
(first_name, last_name, date_of_birth, jersey_num, position_id, nation_id, person_id, sport_id)
VALUES
('Ethan', 'Carter', '1998-03-14', 12, 1, 1, 1, 1),
('Lucas', 'Bennett', '1997-07-22', 88, 2, 1, 2, 1),
('Mason', 'Brooks', '1999-11-08', 26, 3, 2, 3, 1),
('Noah', 'Griffin', '2000-01-19', 54, 4, 3, 4, 1),
('Aiden', 'Ross', '1996-09-30', 21, 5, 4, 5, 1),
('Liam', 'Foster', '1995-12-01', 87, 6, 5, 8, 1);

-- -----------------------------------------------------
-- Player Stats
-- -----------------------------------------------------
INSERT INTO `Player Stats` (player_id, stat_name, stat_value) VALUES
(1, 'Passing Yards', 4250.00),
(1, 'Touchdowns', 31.00),
(2, 'Receiving Yards', 1198.00),
(2, 'Touchdowns', 9.00),
(3, 'Rushing Yards', 1045.00),
(4, 'Tackles', 88.00),
(5, 'Interceptions', 5.00),
(6, 'Receptions', 61.00);

-- -----------------------------------------------------
-- Standing
-- -----------------------------------------------------
INSERT INTO Standing (season_id, league_id, wins, losses, draws, points, `rank`) VALUES
(1, 1, 12, 5, 0, 36, 1),
(2, 1, 10, 7, 0, 30, 2),
(3, 2, 11, 6, 0, 33, 1);

-- -----------------------------------------------------
-- User
-- -----------------------------------------------------
INSERT INTO `User` (user_id) VALUES
(NULL),
(NULL),
(NULL),
(NULL),
(NULL);

-- -----------------------------------------------------
-- Registered User
-- -----------------------------------------------------
INSERT INTO `Registered User` (user_id, date_joined) VALUES
(1, '2026-04-01'),
(2, '2026-04-02'),
(3, '2026-04-03'),
(4, '2026-04-04'),
(5, '2026-04-05');

-- -----------------------------------------------------
-- Account
-- -----------------------------------------------------
INSERT INTO Account (user_id, username, email, password) VALUES
(1, 'sportsfan01', 'sportsfan01@example.com', 'pass123'),
(2, 'footballtalk', 'footballtalk@example.com', 'pass234'),
(3, 'matchdayguy', 'matchdayguy@example.com', 'pass345'),
(4, 'teamtracker', 'teamtracker@example.com', 'pass456'),
(5, 'gridironhub', 'gridironhub@example.com', 'pass567');

-- -----------------------------------------------------
-- Forum
-- -----------------------------------------------------
INSERT INTO Forum (user_id, title, content, created_at) VALUES
(1, 'Best Team This Year', 'I think this season will be very competitive.', '2026-04-05 18:00:00'),
(2, 'Top Players Discussion', 'Who do you think is the most consistent player?', '2026-04-05 18:30:00'),
(3, 'Quarterback Debate', 'My pick for the best quarterback this year is Ethan Carter.', '2026-04-06 10:15:00');

-- -----------------------------------------------------
-- Comments
-- -----------------------------------------------------
INSERT INTO Comments (forum_id, user_id, content, created_at) VALUES
(1, 2, 'I agree, the competition looks strong this year.', '2026-04-05'),
(1, 3, 'My pick is still the same as last season.', '2026-04-05'),
(2, 4, 'I think Ethan Carter is a solid choice.', '2026-04-05'),
(3, 1, 'That is a fair argument, but I still like Lucas Bennett.', '2026-04-06'),
(3, 5, 'The season stats will matter a lot.', '2026-04-06');

-- -----------------------------------------------------
-- Draft
-- -----------------------------------------------------
INSERT INTO Draft (season_id) VALUES
(1),
(2);

-- -----------------------------------------------------
-- Free Agency
-- -----------------------------------------------------
INSERT INTO `Free Agency` (season_id) VALUES
(1),
(2);

-- -----------------------------------------------------
-- Free Agent
-- -----------------------------------------------------
INSERT INTO `Free Agent` (player_id) VALUES
(5),
(6);

-- -----------------------------------------------------
-- FavoritePlayers
-- -----------------------------------------------------
INSERT INTO FavoritePlayers (user_id, player_id) VALUES
(1, 1),
(1, 2),
(2, 3),
(3, 1),
(4, 5),
(5, 6);

-- -----------------------------------------------------
-- Role
-- -----------------------------------------------------
INSERT INTO Role (role_id) VALUES
(NULL),
(NULL),
(NULL);

-- -----------------------------------------------------
-- PersonRole
-- -----------------------------------------------------
INSERT INTO PersonRole (person_id, role_id) VALUES
(9, 1),
(10, 1),
(11, 1),
(12, 2),
(13, 2),
(14, 3);

-- -----------------------------------------------------
-- Staff
-- staff_id must match an existing person_id
-- -----------------------------------------------------
INSERT INTO Staff (staff_id, first_name, last_name, role) VALUES
(12, 'Emma', 'Collins', 'Analyst'),
(13, 'Jacob', 'Hayes', 'Trainer'),
(14, 'Mia', 'Sanders', 'Scout');

-- -----------------------------------------------------
-- TeamStaff
-- skipped because Team data is not inserted in this version
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Referee
-- -----------------------------------------------------
INSERT INTO Referee (first_name, last_name) VALUES
('Daniel', 'Moore'),
('Ryan', 'Cooper'),
('Jason', 'Reed');

-- -----------------------------------------------------
-- LeagueStat
-- -----------------------------------------------------
INSERT INTO LeagueStat (league_id, stat_name, stat_value) VALUES
(1, 'Average Attendance', 68250.00),
(1, 'Average Points Per Game', 24.80),
(2, 'Average Attendance', 30100.00);

-- -----------------------------------------------------
-- Season Stat
-- -----------------------------------------------------
INSERT INTO `Season Stat` (season_id, stat_name, stat_value) VALUES
(1, 'Total Games', 272.00),
(1, 'Average Score', 23.60),
(2, 'Total Games', 272.00),
(3, 'Total Games', 81.00);

-- -----------------------------------------------------
-- College
-- -----------------------------------------------------
INSERT INTO College (college_id, college_name) VALUES
(1, 'Westlake University'),
(2, 'North Valley College'),
(3, 'Central State University'),
(4, 'Pine Hill University');

-- -----------------------------------------------------
-- PlayerCollege
-- -----------------------------------------------------
INSERT INTO PlayerCollege (player_id, college_id) VALUES
(1, 1),
(2, 2),
(3, 3),
(4, 1),
(5, 2),
(6, 4);

-- -----------------------------------------------------
-- Fans
-- -----------------------------------------------------
INSERT INTO Fans (user_id) VALUES
(1),
(2),
(3),
(4);

-- -----------------------------------------------------
-- Tables intentionally skipped in this file
-- due to circular FKs or dependency chain on Team/Stadium/Match:
-- Team, Stadium, Match, Contract, Team Stats, Prediction,
-- FavoriteTeams, TeamPlayers, TeamMatches, PlayerMatches,
-- LeagueTeams, Corrdinator, HeadCoach, AssistantCoach,
-- MatchReferee, MatchStat, Injury, Injury History, FanTeams, Draft Pick
-- -----------------------------------------------------

INSERT INTO `stadium` (`stadium_id`, `team_id`, `nation_id`, `stadium_name`, `city`, `capacity`) VALUES
(1, NULL, 1, 'Old Trafford', 'Manchester', 74879),
(2, NULL, 1, 'Anfield', 'Liverpool', 61276),
(3, NULL, 2, 'Santiago Bernabeu', 'Madrid', 81044),
(4, NULL, 2, 'Camp Nou', 'Barcelona', 99354),
(5, NULL, 3, 'Allianz Arena', 'Munich', 75024),
(6, NULL, 3, 'Signal Iduna Park', 'Dortmund', 81365),
(7, NULL, 4, 'Allianz Stadium', 'Turin', 41507),
(8, NULL, 4, 'San Siro', 'Milan', 75923),
(9, NULL, 5, 'Parc des Princes', 'Paris', 47929),
(10, NULL, 5, 'Groupama Stadium', 'Lyon', 59186);

INSERT INTO `team` (`team_id`, `team_name`, `nation_id`, `stadium_id`, `league_id`) VALUES
(1, 'Manchester United', 1, 1, 1),
(2, 'Liverpool', 1, 2, 1),
(3, 'Real Madrid', 2, 3, 2),
(4, 'Barcelona', 2, 4, 2),
(5, 'Bayern Munich', 3, 5, 3),
(6, 'Borussia Dortmund', 3, 6, 3),
(7, 'Juventus', 4, 7, 4),
(8, 'AC Milan', 4, 8, 4),
(9, 'Paris Saint-Germain', 5, 9, 5),
(10, 'Lyon', 5, 10, 5);

UPDATE `stadium` SET `team_id` = 1 WHERE `stadium_id` = 1;
UPDATE `stadium` SET `team_id` = 2 WHERE `stadium_id` = 2;
UPDATE `stadium` SET `team_id` = 3 WHERE `stadium_id` = 3;
UPDATE `stadium` SET `team_id` = 4 WHERE `stadium_id` = 4;
UPDATE `stadium` SET `team_id` = 5 WHERE `stadium_id` = 5;
UPDATE `stadium` SET `team_id` = 6 WHERE `stadium_id` = 6;
UPDATE `stadium` SET `team_id` = 7 WHERE `stadium_id` = 7;
UPDATE `stadium` SET `team_id` = 8 WHERE `stadium_id` = 8;
UPDATE `stadium` SET `team_id` = 9 WHERE `stadium_id` = 9;
UPDATE `stadium` SET `team_id` = 10 WHERE `stadium_id` = 10;


INSERT INTO FavoriteTeams (user_id, team_id) VALUES
(1, 1),
(1, 2),

(2, 2),
(2, 3),

(3, 1),
(3, 3),

(4, 4),
(4, 5),

(5, 1),
(5, 5);

INSERT INTO `draft pick` (draftpick_id, draft_id, player_id, team_id, pick_number) VALUES
(1, 1, 1, 1, 1),
(2, 1, 2, 2, 2),
(3, 1, 3, 3, 3),
(4, 1, 4, 4, 4),
(5, 1, 5, 5, 5);

-- Manchester United (league 1) vs Liverpool (league 1), season 1 (league 1) -> should PASS
 INSERT INTO `Match` (match_date, home_team_id, away_team_id, stadium_id, league_id, season_id, sport_id)
 VALUES ('2021-01-01', 1, 2, 1, 1, 1, 1);

-- Test: Invalid insert (Real Madrid is La Liga, but season 1 is Premier League) -> should FAIL
INSERT INTO `Match` (match_date, home_team_id, away_team_id, stadium_id, league_id, season_id, sport_id)
VALUES ('2021-01-02', 3, 2, 3, 1, 1, 1);