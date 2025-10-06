from fastapi import FastAPI
from app.api.v1.agent import init_agent, generate_cold_mail_prompt
from app.api.v1.pydanctic_models import AIRequest

v1_app = FastAPI()

@v1_app.get("/health")
async def read_root():
    return {"status": "ok", "version": "v1", "additional_info": "server working fine. Refer to /api/v1/docs for documentation."}

@v1_app.post("/generate_cold_mail")
async def generate_cold_mail(request: AIRequest):
    agent = init_agent()
    """Generate a cold mail based on user data, company info, and cold mailing tips."""
    prompt = generate_cold_mail_prompt(
        user_data=request.user_data,
        company_info=request.company_info,
        cold_mailing_tips=request.cold_mailing_tips
    )

    result = await agent.run(prompt)
    return {"cold_mail": result.output}