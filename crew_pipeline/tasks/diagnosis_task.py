from crewai import Task

class DiagnosisTask:
    @staticmethod
    def create_task(agent):
        return Task(
            description="""
            Analyze the patient's symptoms and medical history to provide a comprehensive preliminary diagnosis.
            
            Patient Information:
            - Gender: {gender}
            - Age: {age}
            - Symptoms: {symptoms}
            - Medical History: {medical_history}
            - Current Medications: {medications}
            - Allergies: {allergies}
            
            Your analysis should include:
            1. Primary differential diagnosis (most likely conditions)
            2. Secondary considerations (less likely but possible conditions)
            3. Red flags or concerning symptoms that require immediate attention
            4. Recommended diagnostic tests or procedures
            5. Confidence level for each potential diagnosis
            6. Risk stratification (low, medium, high risk)
            
            Use your medical expertise to provide a thorough, evidence-based assessment.
            """,
            expected_output="""
            A structured diagnostic assessment containing:
            - Primary diagnosis with confidence percentage
            - Differential diagnosis list (2-3 alternatives)
            - Risk assessment and urgency level
            - Recommended next steps for confirmation
            - Any immediate concerns or red flags
            """,
            agent=agent
        )