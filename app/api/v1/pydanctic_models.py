from pydantic import BaseModel

class AIRequest(BaseModel):
    user_data: str
    company_info: str
    cold_mailing_tips: str