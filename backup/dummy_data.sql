CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    price DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE authors (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255)
);


INSERT INTO authors (name, email) VALUES
    ('Лев Толстой', 'tolstoy@example.com'),
    ('Федор Достоевский', 'dostoevsky@example.com'),
    ('Антон Чехов', 'chekhov@example.com');

INSERT INTO books (title, author, price) VALUES
    ('Война и мир', 'Лев Толстой', 1500.00),
    ('Анна Каренина', 'Лев Толстой', 1200.00),
    ('Преступление и наказание', 'Федор Достоевский', 950.50),
    ('Братья Карамазовы', 'Федор Достоевский', 1100.00),
    ('Вишневый сад', 'Антон Чехов', 700.25),
    ('Чайка', 'Антон Чехов', 650.75);


SELECT * FROM books;
SELECT * FROM authors;
