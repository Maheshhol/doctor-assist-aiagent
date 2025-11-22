from crewai import Crew, Process
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

# Import agents
from agents.diagnostician_agent import DiagnosticianAgent
from agents.treatment_agent import TreatmentAgent
from agents.research_agent import ResearchAgent
from agents.quality_agent import QualityAssuranceAgent

# Import tasks
from tasks.diagnosis_task import DiagnosisTask
from tasks.treatment_task import TreatmentTask
from tasks.research_task import ResearchTask
from tasks.quality_task import QualityAssuranceTask

# Import tools
from tools.medical_tools import (
    MedicalDatabaseTool, 
    DrugInteractionTool, 
    ClinicalGuidelinesTool, 
    SymptomCheckerTool
)

class MedicalCrewOrchestrator:
    def __init__(self):
        load_dotenv()
        
        # Initialize LLM
        self.llm = ChatGroq(
            model="llama-3.1-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0.1
        )
        
        # Initialize tools
        self.tools = [
            MedicalDatabaseTool(),
            DrugInteractionTool(),
            ClinicalGuidelinesTool(),
            SymptomCheckerTool()
        ]
        
        # Initialize agents
        self.diagnostician = DiagnosticianAgent(self.llm)
        self.treatment_specialist = TreatmentAgent(self.llm)
        self.researcher = ResearchAgent(self.llm, self.tools)
        self.quality_assurance = QualityAssuranceAgent(self.llm)
        
        # Initialize tasks
        self.diagnosis_task = DiagnosisTask.create_task(self.diagnostician.get_agent())
        self.research_task = ResearchTask.create_task(self.researcher.get_agent())
        self.treatment_task = TreatmentTask.create_task(self.treatment_specialist.get_agent())
        self.quality_task = QualityAssuranceTask.create_task(self.quality_assurance.get_agent())
        
        # Create crew with sequential process
        self.crew = Crew(
            agents=[
                self.diagnostician.get_agent(),
                self.researcher.get_agent(),
                self.treatment_specialist.get_agent(),
                self.quality_assurance.get_agent()
            ],
            tasks=[
                self.diagnosis_task,
                self.research_task,
                self.treatment_task,
                self.quality_task
            ],
            process=Process.sequential,
            verbose=True
        )
    
    def execute_medical_assessment(self, patient_data):
        """
        Execute the complete medical assessment pipeline
        
        Args:
            patient_data (dict): Patient information including symptoms, history, etc.
        
        Returns:
            str: Complete medical assessment report
        """
        try:
            result = self.crew.kickoff(inputs=patient_data)
            return result
        except Exception as e:
            return f"Error in medical assessment: {str(e)}"
    
    def get_crew_status(self):
        """Get current status of the crew and agents"""
        return {
            "total_agents": len(self.crew.agents),
            "total_tasks": len(self.crew.tasks),
            "process_type": self.crew.process.value,
            "agents": [agent.role for agent in self.crew.agents]
        }