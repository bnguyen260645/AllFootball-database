USE allfootball;

-- Business Rule #4: Match Scheduling
-- Implemented by Philip Huang

DROP FUNCTION IF EXISTS MATCH_CHECKING;

CREATE FUNCTION MATCH_CHECKING (matchID INT) RETURNS BOOLEAN DETERMINISTIC
    BEGIN
        DECLARE compare_date DATE;
        DECLARE tmp_date DATE;
        DECLARE tmp_id INT;
        DECLARE match_error BOOLEAN DEFAULT FALSE;
        DECLARE done BOOLEAN DEFAULT FALSE;

        DECLARE tmp_data_cursor CURSOR FOR
        SELECT match_date, match_id FROM `match`;

        DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

        SELECT match_date INTO compare_date
        FROM `match`
        WHERE match_id = matchID;


        OPEN tmp_data_cursor;
            my_for_loop:LOOP
                FETCH tmp_data_cursor INTO tmp_date, tmp_id;
                IF done THEN
                    LEAVE my_for_loop;
                END IF;

                IF tmp_date = compare_date && tmp_id != matchID THEN
                    SET match_error = TRUE;
                    LEAVE my_for_loop;
                END IF;

            END LOOP my_for_loop;
        CLOSE tmp_data_cursor;

        RETURN match_error;

END;



SELECT MATCH_CHECKING(4);

-- Business Rule #11: Fan Engagement and Personalization
-- Implemented by Philip Huang

DROP PROCEDURE IF EXISTS USER_FAVORITES;

CREATE PROCEDURE USER_FAVORITES (registered_userID INT)
    BEGIN
        SELECT `registered user`.user_id AS UserID,
               `favoriteplayers`.player_id AS FavoritePlayer,
               `favoriteteams`.team_id AS FavoriteTeam
        FROM `registered user`
        JOIN `favoriteplayers` ON favoriteplayers.user_id = `registered user`.user_id
        JOIN `favoriteteams` ON favoriteteams.user_id = `registered user`.user_id
        WHERE `registered user`.user_id = registered_userID
        ORDER BY UserID ASC;
    END;

CALL USER_FAVORITES(1);



-- Business Rule #8: Draft and Recruitment System Integrity
-- Implemented by Vedant Joshi


-- After we had come up with the rules, I realized that even though we added draftpick_id, we completely forgot
-- to add an attribute that could track the order of the draft picks which is the core essence of the Draft system. That's why I ended up adding a pick_number attribute to draft pick.

DELIMITER $$

CREATE TRIGGER validate_draft_pick_advanced
BEFORE INSERT ON `draft pick`
FOR EACH ROW
BEGIN
    DECLARE max_pick INT;
    DECLARE contract_count INT;
    DECLARE free_agent_count INT;

    -- sequential pick order

    SELECT MAX(pick_number)
    INTO max_pick
    FROM `draft pick`
    WHERE draft_id = NEW.draft_id;

    IF max_pick IS NULL THEN
        IF NEW.pick_number <> 1 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'First pick must be pick_number = 1';
        END IF;
    ELSE
        IF NEW.pick_number <> max_pick + 1 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Pick number must follow sequential order';
        END IF;
    END IF;

    -- cant draft player that's already under contract.

    SELECT COUNT(*)
    INTO contract_count
    FROM Contract c
    WHERE c.player_id = NEW.player_id;

    IF contract_count > 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Player is already under contract and cannot be drafted';
    END IF;

    -- ensure that player is draft eligible

    SELECT COUNT(*)
    INTO free_agent_count
    FROM `free agent` fa
    WHERE fa.player_id = NEW.player_id;

    IF free_agent_count = 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Player is not draft eligible (not a free agent)';
    END IF;

    -- prevent duplicate players from being selected ( selecting same player_id)

    IF EXISTS (
        SELECT 1
        FROM `draft pick` dp
        WHERE dp.draft_id = NEW.draft_id
        AND dp.player_id = NEW.player_id
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Player already selected in this draft';
    END IF;

END$$

DELIMITER ;



-- Business Rule #1: User Access Control
-- Implemented by Ben Nguyen


DROP FUNCTION IF EXISTS IS_REGISTERED_USER;

CREATE FUNCTION IS_REGISTERED_USER (user_id INT) RETURNS BOOL
    BEGIN
        DECLARE is_registered INT;
        SELECT COUNT(*)
        INTO is_registered
        FROM `Registered User`
        WHERE `Registered User`.user_id = user_id;

        RETURN is_registered > 0;

    END;

DROP TRIGGER IF EXISTS UNREGISTERED_FORUM_TRG;

CREATE TRIGGER UNREGISTERED_FORUM_TRG BEFORE INSERT ON Forum
    FOR EACH ROW
        BEGIN
            IF NOT IS_REGISTERED_USER(NEW.user_id) THEN
                SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'You must be registered to post a forum';
            END IF;
        END;

DROP TRIGGER IF EXISTS UNREGISTERED_COMMENT_TRG;

CREATE TRIGGER UNREGISTERED_COMMENT_TRG BEFORE INSERT ON Comments
    FOR EACH ROW
        BEGIN
            IF NOT IS_REGISTERED_USER(NEW.user_id) THEN
                SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'You must be registered to post a comment';
            END IF;
        END;

DROP TRIGGER IF EXISTS UNREGISTERED_PREDICTION_TRG;

CREATE TRIGGER UNREGISTERED_PREDICTION_TRG BEFORE INSERT ON Prediction
    FOR EACH ROW
        BEGIN
            IF NOT IS_REGISTERED_USER(NEW.user_id) THEN
                SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'You must be registered to create a prediction';
            END IF;
        END;