# imports for loading environment variables
import os
from dotenv import load_dotenv
load_dotenv()

# imports for pydantic-ai
from pydantic_ai import Agent
from pydantic_ai.models.groq import GroqModel
from pydantic_ai.providers.groq import GroqProvider

# Initialize the Groq model with the API key from environment variables
model = GroqModel(
    'qwen/qwen3-32b', provider=GroqProvider(api_key=os.getenv("GROQ_API_KEY"))
)

def init_agent():
    """Initialize and return the AI agent."""
    return Agent(model=model)

def generate_cold_mail_prompt(user_data: str, company_info: str, cold_mailing_tips: str) -> str:
    """Generate a prompt for creating a cold mail."""
    prompt = (
        f"Using the following user data: {user_data}, "
        f"company info: {company_info}, and cold mailing tips: {cold_mailing_tips}, "
        "create a professional and engaging cold mail."
    )
    return prompt



