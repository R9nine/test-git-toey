CREATE TABLE characters (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name_th VARCHAR(255),
    name_en VARCHAR(255),
    date_of_record DATE
);

INSERT INTO characters (name_th, name_en, date_of_record) 
VALUES ('เรียวเมง สุคุนะ', 'Ryomen Sukuna', '1900-01-01');

UPDATE characters
SET date_of_record = '2024-07-18'
WHERE name_th = 'คุกิซาคิ';

DELETE FROM characters
WHERE name_en = 'Fushiguro Megumi';

mysqldump -u username -p database_name > database.sql
