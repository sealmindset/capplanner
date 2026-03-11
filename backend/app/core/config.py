from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    app_name: str = "CapPlanner"
    debug: bool = False

    # Database
    database_url: str = "postgresql+asyncpg://capplanner:capplanner@localhost:5432/capplanner"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Auth - Azure AD / Entra ID
    azure_client_id: str = ""
    azure_client_secret: str = ""
    azure_tenant_id: str = ""
    azure_authority: str = ""
    session_secret: str = "change-me-in-production"

    # CORS
    cors_origins: list[str] = ["http://localhost:3000"]

    # Azure OpenAI
    azure_openai_endpoint: str = ""
    azure_openai_api_key: str = ""
    azure_openai_deployment: str = "gpt-4"
    azure_openai_api_version: str = "2024-02-01"

    # Integrations
    jira_url: str = ""
    jira_api_token: str = ""
    jira_email: str = ""

    oracle_ebs_url: str = ""
    oracle_ebs_api_key: str = ""

    tempo_api_token: str = ""
    tempo_base_url: str = ""

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    @property
    def azure_authority_url(self) -> str:
        return self.azure_authority or f"https://login.microsoftonline.com/{self.azure_tenant_id}"


settings = Settings()
