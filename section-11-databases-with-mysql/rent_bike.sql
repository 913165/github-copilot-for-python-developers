USE bike_rental;

DROP PROCEDURE IF EXISTS rent_bike;

DELIMITER //

CREATE PROCEDURE rent_bike(
    IN p_customer_id INT,
    IN p_bike_id INT,
    IN p_days INT
)
BEGIN
    DECLARE v_free BOOLEAN;
    DECLARE EXIT HANDLER FOR NOT FOUND
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Bike not found';

    SELECT free INTO v_free
    FROM bikes
    WHERE id = p_bike_id
    FOR UPDATE;

    IF NOT (v_free <=> TRUE) THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'This bike is not free';
    END IF;

    INSERT INTO rentals (customer_id, bike_id, start_date, days)
    VALUES (p_customer_id, p_bike_id, CURDATE(), p_days);

    UPDATE bikes SET free = FALSE WHERE id = p_bike_id;
END //

DELIMITER ;
