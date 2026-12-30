
import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
host = 'localhost'
port = 5432
user = 'postgres'
password = os.environ["password"]
db_name = 'github_analytics'

engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db_name}')

upserts = {
    "issues": """
        INSERT INTO issues (id, number, title, state, created_at, closed_at, is_pr, user_login, comments)
        SELECT id, number, title, state, created_at, closed_at, is_pr, user_login, comments
        FROM stg_issues
        ON CONFLICT (id) DO UPDATE SET
            number = EXCLUDED.number,
            title = EXCLUDED.title,
            state = EXCLUDED.state,
            created_at = EXCLUDED.created_at,
            closed_at = EXCLUDED.closed_at,
            is_pr = EXCLUDED.is_pr,
            user_login = EXCLUDED.user_login,
            comments = EXCLUDED.comments
    """,
    "commits": """
        INSERT INTO commits (sha, author_login, commit_date)
        SELECT sha, author_login, commit_date
        FROM stg_commits
        ON CONFLICT (sha) DO UPDATE SET
            author_login = EXCLUDED.author_login,
            commit_date = EXCLUDED.commit_date
    """,
    "contributors": """
        INSERT INTO contributors (id, login, contributions)
        SELECT id, login, contributions
        FROM stg_contributors
        ON CONFLICT (id) DO UPDATE SET
            login = EXCLUDED.login,
            contributions = EXCLUDED.contributions
    """
}

for name in ["issues", "commits", "contributors"]:
    df = pd.read_parquet(f"silver/{name}.parquet")
    df.to_sql(
        f"stg_{name}",
        engine,
        if_exists= "replace",
        index= False
    )

    with engine.begin() as conn:
        conn.execute(text(upserts[name]))
    print(f'Data {name} loaded to postgres successfully')
