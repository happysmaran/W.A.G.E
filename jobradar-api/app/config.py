from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Environment-variable defaults, used to seed runtime_config at startup.

    After startup, settings are mutable via the /settings API (see
    services/runtime_config.py) and persisted to the DB — these env vars
    only matter for the very first run, or after clearing WAGE.db.
    """

    ollama_base_url: str = "http://localhost:11434"
    ollama_api_key: str | None = None
    ollama_model: str = "llama3.1:8b"
    ollama_num_ctx: int = 4096
    mock_llm: bool = False

    # Job-feed poller (see services/job_feed.py). Feeds pull from public ATS
    # board APIs (Greenhouse/Lever/Ashby) on a timer; new postings are staged
    # for review, never auto-imported.
    mock_scraper: bool = False
    feed_poll_interval_seconds: int = 1800  # 30 min
    feed_poll_enabled: bool = True

    # Required on any deployment reachable by others: the API holds resumes and
    # has no user accounts. Empty leaves it open for single-machine use.
    api_token: str = ""

    # Browser origins allowed to call the API, so an unrelated website the user
    # visits can't read their data. The regex covers Electron, which serves the
    # UI from a random localhost port (see main.js).
    cors_origins: list[str] = []
    cors_origin_regex: str = r"http://(localhost|127\.0\.0\.1)(:\d+)?"

    class Config:
        env_prefix = "WAGE_"


settings = Settings()