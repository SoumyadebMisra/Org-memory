CREATE TABLE IF NOT EXISTS companies (
    id uuid PRIMARY KEY,
    name text NOT NULL
);

CREATE TABLE IF NOT EXISTS company_memberships (
    company_id uuid NOT NULL REFERENCES companies (id),
    user_id uuid NOT NULL,
    role text NOT NULL CHECK (role IN ('admin', 'employee')),
    token_digest bytea NOT NULL UNIQUE,
    expires_at timestamptz NOT NULL,
    PRIMARY KEY (company_id, user_id)
);

CREATE TABLE IF NOT EXISTS company_documents (
    company_id uuid NOT NULL REFERENCES companies (id),
    id uuid NOT NULL,
    title text NOT NULL,
    content text NOT NULL,
    PRIMARY KEY (company_id, id)
);

CREATE TABLE IF NOT EXISTS company_graphs (
    company_id uuid PRIMARY KEY REFERENCES companies (id),
    graph jsonb NOT NULL
);
