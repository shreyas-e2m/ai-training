CREATE TABLE IF NOT EXISTS greetings (
    id SERIAL PRIMARY KEY,
    message TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO greetings (message)
SELECT 'Hello world from Postgres!'
WHERE NOT EXISTS (SELECT 1 FROM greetings);
