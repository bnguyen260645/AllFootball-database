USE allfootball;

SELECT * FROM favoriteplayers;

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

DROP PROCEDURE IF EXISTS USER_FAVORITES (registered_userID INT) RETURNS INT


SELECT MATCH_CHECKING(4);