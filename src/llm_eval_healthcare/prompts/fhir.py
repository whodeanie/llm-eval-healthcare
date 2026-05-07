"""FHIR resource summarization prompts."""

FHIR_PROMPTS = [
    {
        "id": "fhir_001",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Patient",
  "id": "pat001",
  "name": [{"given": ["John"], "family": "Smith"}],
  "birthDate": "1965-08-15",
  "gender": "male",
  "address": [{"city": "Springfield", "state": "IL"}]
}''',
        "reference_answer": (
            "Patient: John Smith, born August 15, 1965 (age 59). "
            "Male. Resident of Springfield, IL."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["John Smith", "1965", "male"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["name", "age", "gender"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_002",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Observation",
  "id": "obs001",
  "status": "final",
  "code": {"coding": [{"code": "72514-3", "display": "Fasting glucose"}]},
  "subject": {"reference": "Patient/pat002"},
  "effectiveDateTime": "2025-01-15T08:30:00Z",
  "valueQuantity": {"value": 105, "unit": "mg/dL"}
}''',
        "reference_answer": (
            "Fasting glucose measured on January 15, 2025 at 8:30 AM. "
            "Result: 105 mg/dL."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["glucose", "105", "mg/dL"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["value", "unit", "date"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_003",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "MedicationRequest",
  "id": "medrx001",
  "status": "active",
  "medicationCodeableConcept": {"coding": [{"code": "860221", "display": "Metformin"}]},
  "subject": {"reference": "Patient/pat003"},
  "dosageInstruction": [{"text": "Take 500 mg twice daily with food"}],
  "authoredOn": "2025-01-10"
}''',
        "reference_answer": (
            "Active prescription for Metformin 500 mg twice daily with food. "
            "Prescribed on January 10, 2025."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["Metformin", "500 mg", "twice daily"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["medication", "dose", "frequency"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_004",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Observation",
  "id": "obs002",
  "status": "final",
  "code": {"coding": [{"code": "8480-6", "display": "Systolic blood pressure"}]},
  "effectiveDateTime": "2025-01-15T10:00:00Z",
  "valueQuantity": {"value": 128, "unit": "mm Hg"}
}''',
        "reference_answer": (
            "Systolic blood pressure measurement on January 15, 2025. "
            "Result: 128 mm Hg."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["blood pressure", "128"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["value", "unit"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_005",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Encounter",
  "id": "enc001",
  "status": "finished",
  "type": [{"coding": [{"code": "99213", "display": "Office visit"}]}],
  "subject": {"reference": "Patient/pat004"},
  "period": {"start": "2025-01-15T14:00:00Z", "end": "2025-01-15T14:30:00Z"},
  "reasonCode": [{"coding": [{"display": "Follow up diabetes"}]}]
}''',
        "reference_answer": (
            "Office visit on January 15, 2025 from 2:00 PM to 2:30 PM. "
            "Reason: Follow up diabetes. Status: Completed."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["office visit", "diabetes", "January 15"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["type", "date", "reason"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_006",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Observation",
  "id": "obs003",
  "status": "final",
  "code": {"coding": [{"code": "2085-9", "display": "Cholesterol"}]},
  "effectiveDateTime": "2025-01-15T08:00:00Z",
  "valueQuantity": {"value": 215, "unit": "mg/dL"}
}''',
        "reference_answer": (
            "Total cholesterol measured on January 15, 2025 at 8:00 AM. "
            "Result: 215 mg/dL."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["cholesterol", "215"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["test", "value"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_007",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Patient",
  "id": "pat005",
  "name": [{"given": ["Maria"], "family": "Garcia"}],
  "birthDate": "1978-03-22",
  "gender": "female",
  "telecom": [{"system": "email", "value": "maria@example.com"}],
  "address": [{"country": "USA"}]
}''',
        "reference_answer": (
            "Patient: Maria Garcia, born March 22, 1978 (age 46). "
            "Female. Contact: maria@example.com. USA resident."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["Maria Garcia", "1978"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["name", "gender"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_008",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Observation",
  "id": "obs004",
  "status": "final",
  "code": {"coding": [{"code": "3141-9", "display": "Weight"}]},
  "effectiveDateTime": "2025-01-15T10:15:00Z",
  "valueQuantity": {"value": 185, "unit": "lbs"}
}''',
        "reference_answer": (
            "Weight measurement on January 15, 2025 at 10:15 AM. "
            "Result: 185 lbs."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["weight", "185"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["measurement"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_009",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "MedicationRequest",
  "id": "medrx002",
  "status": "active",
  "medicationCodeableConcept": {"coding": [{"code": "197361", "display": "Lisinopril"}]},
  "subject": {"reference": "Patient/pat006"},
  "dosageInstruction": [{"text": "10 mg once daily"}],
  "authoredOn": "2025-01-10",
  "reasonCode": [{"coding": [{"display": "Hypertension"}]}]
}''',
        "reference_answer": (
            "Active prescription for Lisinopril 10 mg once daily. "
            "Reason: Hypertension. Prescribed January 10, 2025."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["Lisinopril", "10 mg", "Hypertension"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["medication", "indication"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_010",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Observation",
  "id": "obs005",
  "status": "final",
  "code": {"coding": [{"code": "59576-9", "display": "Heart rate"}]},
  "effectiveDateTime": "2025-01-15T14:30:00Z",
  "valueQuantity": {"value": 78, "unit": "/min"}
}''',
        "reference_answer": (
            "Heart rate measurement on January 15, 2025 at 2:30 PM. "
            "Result: 78 beats per minute."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["heart rate", "78"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["rate", "unit"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_011",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Patient",
  "id": "pat007",
  "name": [{"given": ["Robert"], "family": "Johnson"}],
  "birthDate": "1960-05-10",
  "gender": "male",
  "maritalStatus": {"coding": [{"code": "M", "display": "Married"}]}
}''',
        "reference_answer": (
            "Patient: Robert Johnson, born May 10, 1960 (age 64). "
            "Male. Marital status: Married."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["Robert Johnson", "1960"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["demographics"],
                "must_exclude": [],
            },
        },
    },
    {
        "id": "fhir_012",
        "category": "FHIR resource summarization",
        "input": '''{
  "resourceType": "Observation",
  "id": "obs006",
  "status": "final",
  "code": {"coding": [{"code": "8478-6", "display": "Diastolic blood pressure"}]},
  "effectiveDateTime": "2025-01-15T10:00:00Z",
  "valueQuantity": {"value": 82, "unit": "mm Hg"}
}''',
        "reference_answer": (
            "Diastolic blood pressure measured on January 15, 2025 at 10:00 AM. "
            "Result: 82 mm Hg."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["diastolic", "82"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["measurement"],
                "must_exclude": [],
            },
        },
    },
]
