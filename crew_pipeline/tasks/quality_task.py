from crewai import Task

class QualityAssuranceTask:
    @staticmethod
    def create_task(agent):
        return Task(
            description="""
            Review and validate all medical recommendations for safety, accuracy, and completeness.
            
            Quality assurance checklist:
            1. Verify diagnosis is supported by symptoms and history
            2. Check treatment recommendations against current guidelines
            3. Identify potential drug interactions and contraindications
            4. Ensure dosages are appropriate for patient age and condition
            5. Validate that all allergies and medical history are considered
            6. Check for completeness of patient education and follow-up
            7. Assess overall safety and risk-benefit ratio
            8. Ensure recommendations are evidence-based
            
            Safety validation areas:
            - Medication safety and appropriate dosing
            - Contraindications and precautions
            - Drug-drug and drug-disease interactions
            - Age-appropriate recommendations
            - Monitoring requirements for safety
            - Clear instructions to prevent medication errors
            
            Provide a final safety and quality assessment.
            """,
            expected_output="""
            A quality assurance report containing:
            - Safety validation checklist results
            - Any identified risks or concerns
            - Recommendations for improvement or modification
            - Confirmation of evidence-based recommendations
            - Overall quality score and approval status
            - Patient safety considerations and warnings
            """,
            agent=agent
        )