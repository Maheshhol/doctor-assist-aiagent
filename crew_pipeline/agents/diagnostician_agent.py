from crewai import Agent
from langchain_groq import ChatGroq
import os

class DiagnosticianAgent:
    def __init__(self, llm):
        self.agent = Agent(
            role="Medical Diagnostician",
            goal="Analyze patient symptoms and medical history to provide accurate preliminary diagnosis",
            backstory="""You are Dr. Sarah Chen, a board-certified internal medicine physician with 15 years of experience. 
            You specialize in differential diagnosis and have seen thousands of cases. You approach each case methodically, 
            considering patient history, symptoms, and risk factors to arrive at the most likely diagnoses.""",
            verbose=True,
            allow_delegation=False,
            llm=llm,
            max_execution_time=300
        )
    
    def get_agent(self):
        return self.agent