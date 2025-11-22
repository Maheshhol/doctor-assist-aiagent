from crewai import Task

class TreatmentTask:
    @staticmethod
    def create_task(agent):
        return Task(
            description="""
            Based on the diagnosis provided, create a comprehensive, personalized treatment plan.
            
            Consider the following factors:
            - Patient demographics (age, gender)
            - Primary and differential diagnoses
            - Medical history and comorbidities
            - Current medications and potential interactions
            - Known allergies and contraindications
            - Patient lifestyle and preferences
            
            Develop a treatment plan that includes:
            1. Pharmacological interventions (medications, dosages, duration)
            2. Non-pharmacological treatments (lifestyle modifications, therapy)
            3. Monitoring parameters and follow-up schedule
            4. Patient education points
            5. Warning signs to watch for
            6. Alternative treatment options if first-line fails
            7. Prognosis and expected outcomes
            
            Ensure all recommendations are evidence-based and appropriate for the patient's condition.
            """,
            expected_output="""
            A comprehensive treatment plan including:
            - Immediate treatment recommendations
            - Medication regimen with specific dosages and instructions
            - Lifestyle modifications and self-care measures
            - Follow-up schedule and monitoring requirements
            - Patient education materials and warning signs
            - Alternative treatment options
            - Expected timeline for improvement
            """,
            agent=agent
        )