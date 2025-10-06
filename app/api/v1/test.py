import os
from dotenv import load_dotenv
load_dotenv()
print(os.getenv("GROQ_API_KEY"))  # Debugging line to check if the key is loaded


# get user data and company info and cold mailing tips
# ask to create a cold mail using the above info
# return the created cold mail

from agent import generate_cold_mail_prompt

prompt = generate_cold_mail_prompt(
    user_data="Experienced software developer with a background in AI.",
    company_info="Tech Innovators Inc., a leading AI solutions provider.",
    cold_mailing_tips="Keep it concise, highlight benefits, and include a clear call to action."
)
print("Generated Prompt:", prompt)  # Debugging line to check the generated prompt