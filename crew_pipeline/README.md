# Medical AI Crew Pipeline

A sophisticated multi-agent system for medical diagnosis and treatment planning using CrewAI framework.

## Architecture Overview

### Agents

1. **Diagnostician Agent** (`Dr. Sarah Chen`)
   - Role: Medical Diagnostician
   - Expertise: Differential diagnosis, internal medicine
   - Responsibility: Analyze symptoms and provide preliminary diagnosis

2. **Research Agent** (`Dr. Emily Watson`)
   - Role: Medical Research Specialist
   - Expertise: Evidence-based medicine, medical databases
   - Responsibility: Gather latest research and clinical guidelines

3. **Treatment Agent** (`Dr. Michael Rodriguez`)
   - Role: Treatment Specialist
   - Expertise: Clinical pharmacology, personalized medicine
   - Responsibility: Develop comprehensive treatment plans

4. **Quality Assurance Agent** (`Dr. James Park`)
   - Role: Medical Quality Assurance Specialist
   - Expertise: Patient safety, risk management
   - Responsibility: Validate recommendations for safety and accuracy

### Pipeline Flow

```
Patient Input → Diagnostician → Researcher → Treatment Specialist → Quality Assurance → Final Report
```

### Tasks

1. **Diagnosis Task**: Comprehensive symptom analysis and differential diagnosis
2. **Research Task**: Evidence-based research and guideline validation
3. **Treatment Task**: Personalized treatment plan development
4. **Quality Task**: Safety validation and quality assurance

### Tools

- Medical Database Search
- Drug Interaction Checker
- Clinical Guidelines Search
- Symptom Analyzer

## Usage

```python
from crew_pipeline import MedicalCrewOrchestrator

# Initialize the crew
crew = MedicalCrewOrchestrator()

# Patient data
patient_data = {
    "gender": "Female",
    "age": 45,
    "symptoms": "chest pain, shortness of breath",
    "medical_history": "hypertension, diabetes",
    "medications": "metformin, lisinopril",
    "allergies": "penicillin"
}

# Execute assessment
result = crew.execute_medical_assessment(patient_data)
```

## Features

- **Multi-Agent Collaboration**: Specialized agents work together
- **Sequential Processing**: Structured workflow ensures quality
- **Evidence-Based**: Research agent validates with latest guidelines
- **Safety First**: Quality assurance agent ensures patient safety
- **Comprehensive**: Complete diagnosis to treatment pipeline