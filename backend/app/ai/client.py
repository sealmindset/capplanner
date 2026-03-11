from openai import AsyncAzureOpenAI

from app.core.config import settings


def get_ai_client() -> AsyncAzureOpenAI:
    """Get Azure OpenAI client."""
    return AsyncAzureOpenAI(
        azure_endpoint=settings.azure_openai_endpoint,
        api_key=settings.azure_openai_api_key,
        api_version=settings.azure_openai_api_version,
    )


async def ai_completion(system_message: str, user_message: str, temperature: float = 0.3) -> str:
    """Run an AI completion with the configured Azure OpenAI deployment."""
    client = get_ai_client()
    response = await client.chat.completions.create(
        model=settings.azure_openai_deployment,
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message},
        ],
        temperature=temperature,
        max_tokens=2000,
    )
    return response.choices[0].message.content or ""
