source .venv/bin/activate
=======hadis with ref
SELECT *
FROM `hadith`
INNER JOIN `hadith_refs` ON `hadith`.`id` = `hadith_refs`.`hadith_id`
WHERE `hadith`.`sura_id` = '1'
  AND `hadith`.`verse_number` = '1';

======translate
SELECT * FROM `t_fa_fooladvand` WHERE `t_fa_fooladvand`.`ID` ='263';


============ Get aya by roots


CALL GetVersesByRoot('علم');

=========
DELIMITER //

DROP PROCEDURE IF EXISTS GetVersesByRoot//

CREATE PROCEDURE GetVersesByRoot(IN p_root VARCHAR(255))
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE v_letter VARCHAR(10);
    DECLARE v_number BIGINT;
    DECLARE v_title LONGTEXT;
    DECLARE v_sql TEXT;

    DECLARE cur CURSOR FOR
        SELECT
            LPAD(CAST(e.Ejmali_Letter AS CHAR), 2, '0'),
            e.Ejmali_Number,
            e.Ejmali_Text
        FROM Ejmali_Risheh e
        WHERE e.Ejmali_SearchRisheh = p_root;

    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;

    DROP TEMPORARY TABLE IF EXISTS tmp_verses;

    CREATE TEMPORARY TABLE tmp_verses (
        root VARCHAR(255),
        title LONGTEXT,
        tafsili_text LONGTEXT,
        surah INT,
        ayah INT,
        arabic LONGTEXT
    );

    OPEN cur;

    read_loop: LOOP
        FETCH cur INTO v_letter, v_number, v_title;

        IF done THEN
            LEAVE read_loop;
        END IF;

        IF v_letter NOT REGEXP '^[0-9A-Za-z_]+$' THEN
            SIGNAL SQLSTATE '45000'
                SET MESSAGE_TEXT = 'نام گروه تفصیلی نامعتبر است';
        END IF;

        SET v_sql = CONCAT(
            'INSERT INTO tmp_verses (root, title, tafsili_text, surah, ayah, arabic) ',
            'SELECT ?, ?, t.tafsili_text, t.tafsili_soureh, t.tafsili_ayeh, q.QuranText_Arabic ',
            'FROM Tafsili_', v_letter, ' t ',
            'LEFT JOIN Quran_Ar_Fa_En q ',
            '  ON q.QuranText_SourehNO = t.tafsili_soureh ',
            ' AND q.QuranText_AyehNO   = t.tafsili_ayeh ',
            'WHERE t.tafsili_number = ?'
        );

        PREPARE stmt FROM v_sql;
        EXECUTE stmt USING p_root, v_title, v_number;
        DEALLOCATE PREPARE stmt;
    END LOOP;

    CLOSE cur;

    SELECT *
    FROM tmp_verses
    ORDER BY surah, ayah;
END//

DELIMITER ;

==========
