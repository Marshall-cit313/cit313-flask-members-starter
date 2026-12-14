-- The members database (SQLite). Created the first time Flask runs.
-- Run > Reset Database (or: flask --app app init-db) deletes it and rebuilds it from this file.
DROP TABLE IF EXISTS member;

CREATE TABLE member (
  m_ID           INTEGER PRIMARY KEY AUTOINCREMENT,
  m_Username     VARCHAR(50)  NOT NULL UNIQUE,
  m_PasswordHash VARCHAR(255) NOT NULL,   -- made with generate_password_hash(), never the plain password
  m_DisplayName  VARCHAR(100) NOT NULL
);

-- Username CIT313, password student
INSERT INTO member (m_Username, m_PasswordHash, m_DisplayName)
VALUES ('CIT313', 'scrypt:32768:8:1$HYh7ybLrMYX1p1AA$51ab93cb1008b674f6d0df6bfc707083e0b0cc061dadc0ab341163033981bc1772c8f4ffe26ed7e5252e2a822f966265e61fe0d9463b7d9938b77927fcd6a45b', 'CIT 313 Student');
