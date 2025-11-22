from crewai import Agent
from langchain_groq import ChatGroq

class TreatmentAgent:
    def __init__(self, llm):
        self.agent = Agent(
            role="Treatment Specialist",
            goal="Develop comprehensive, evidence-based treatment plans tailored to individual patients",
            backstory="""You are Dr. Michael Rodriguez, a clinical pharmacologist and treatment specialist with expertise 
            in personalized medicine. You have 12 years of experience in developing treatment protocols and have published 
            research on drug interactions and personalized therapy. You consider patient age, medical history, allergies, 
            and current medications when creating treatment plans.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            max_execution_time=300
        )
    
    def get_agent(self):
        return self.agent