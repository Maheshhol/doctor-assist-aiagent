from crewai import Task

class ResearchTask:
    @staticmethod
    def create_task(agent):
        return Task(
            description="""
            Research the latest medical evidence and guidelines related to the diagnosed condition.
            
            Focus areas for research:
            1. Current clinical practice guidelines for the diagnosed condition
            2. Recent studies on treatment effectiveness
            3. Drug interaction databases and contraindications
            4. Patient safety considerations and adverse effects
            5. Alternative treatment modalities and their evidence base
            6. Prognosis and outcome data
            
            Search for:
            - Peer-reviewed medical literature
            - Clinical practice guidelines from medical societies
            - FDA safety communications and drug labels
            - Systematic reviews and meta-analyses
            - Current treatment protocols from major medical centers
            
            Provide evidence-based support for the diagnosis and treatment recommendations.
            """,
            expected_output="""
            A research summary containing:
            - Current evidence supporting the diagnosis
            - Latest treatment guidelines and recommendations
            - Safety considerations and contraindications
            - Quality of evidence ratings for key recommendations
            - Recent developments in treatment approaches
            - Relevant clinical studies and their findings
            """,
            agent=agent
        )