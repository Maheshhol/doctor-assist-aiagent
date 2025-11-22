from crewai import Agent
from langchain_groq import ChatGroq

class ResearchAgent:
    def __init__(self, llm, tools):
        self.agent = Agent(
            role="Medical Research Specialist",
            goal="Gather latest medical research and evidence to support diagnosis and treatment decisions",
            backstory="""You are Dr. Emily Watson, a medical researcher and evidence-based medicine specialist. 
            You have access to medical databases and stay current with the latest research publications. 
            You excel at finding relevant studies, clinical guidelines, and treatment protocols to support 
            clinical decision-making.""",
            verbose=True,
            allow_delegation=False,
            tools=tools,
            llm=llm,
            max_execution_time=400
        )
    
    def get_agent(self):
        return self.agent