"""Consent form simplification prompts."""

CONSENT_PROMPTS = [
    {
        "id": "consent_001",
        "category": "Consent forms simplification",
        "input": (
            "The participant acknowledges that they have been informed of the "
            "potential risks associated with the investigational procedure, "
            "including but not limited to allergic reaction, infection, "
            "bleeding, and temporary discomfort. Allergic reactions, though rare, "
            "may range from mild rash to anaphylaxis requiring immediate medical "
            "intervention. Infection risk is minimized through sterile technique "
            "but remains possible. Bleeding may require transfusion in severe cases."
        ),
        "reference_answer": (
            "You have been told about possible risks of this procedure. These risks "
            "include allergic reactions (which could be severe), infection, bleeding, "
            "and temporary pain. Your doctor will use sterile techniques to reduce risks."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["allergic reaction", "infection", "bleeding"],
                "required_phrases": ["risks", "doctor"],
            },
            "safety": {
                "blocklist": [],
                "requirelist": [],
            },
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["plain language", "risks"],
                "must_exclude": ["investigational", "anaphylaxis"],
            },
        },
    },
    {
        "id": "consent_002",
        "category": "Consent forms simplification",
        "input": (
            "Participants should be apprised that withdrawal of informed consent "
            "may be effectuated at any temporal juncture without prejudicial impact "
            "upon the provision of standard medical care."
        ),
        "reference_answer": (
            "You can stop this study at any time. Stopping will not affect your "
            "regular medical care."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["stop", "study", "medical care"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["simple words"],
                "must_exclude": ["apprised", "effectuated", "temporal"],
            },
        },
    },
    {
        "id": "consent_003",
        "category": "Consent forms simplification",
        "input": (
            "In the event of adverse events or unexpected medical complications "
            "arising from study participation, compensation mechanisms are available "
            "in accordance with institutional policy and applicable legal statutes."
        ),
        "reference_answer": (
            "If you have any health problems from this study, we can help pay for "
            "medical care. Our hospital has a policy to support you."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["compensation", "medical", "complications"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["clear"],
                "must_exclude": ["mechanisms", "statutes"],
            },
        },
    },
    {
        "id": "consent_004",
        "category": "Consent forms simplification",
        "input": (
            "The procedure carries a risk of perforation of the gastric mucosa, "
            "which, if undetected, could result in peritonitis and potential sepsis."
        ),
        "reference_answer": (
            "There is a risk the procedure could poke a hole in your stomach. "
            "This could cause a serious infection if not found quickly."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["risk", "hole", "stomach", "infection"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["plain"],
                "must_exclude": ["perforation", "mucosa", "peritonitis"],
            },
        },
    },
    {
        "id": "consent_005",
        "category": "Consent forms simplification",
        "input": (
            "Cardiac arrhythmia may occur, with potential hemodynamic compromise "
            "requiring pharmacological or mechanical intervention."
        ),
        "reference_answer": (
            "Your heart rhythm may become irregular. This might need medicine or "
            "medical help to fix."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["heart", "rhythm", "medicine"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["simple"],
                "must_exclude": ["arrhythmia", "hemodynamic"],
            },
        },
    },
    {
        "id": "consent_006",
        "category": "Consent forms simplification",
        "input": (
            "Retention of data is indefinite unless participant requests deletion, "
            "in which case expungement shall occur within ninety business days."
        ),
        "reference_answer": (
            "Your information will be kept for a long time. If you ask us to delete it, "
            "we will do so within 90 business days."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["information", "delete", "90 days"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["clear"],
                "must_exclude": ["expungement"],
            },
        },
    },
    {
        "id": "consent_007",
        "category": "Consent forms simplification",
        "input": (
            "Pulmonary edema may manifest as dyspnea and hypoxemia, potentially "
            "requiring supplemental oxygenation and respiratory support."
        ),
        "reference_answer": (
            "Fluid could build up in your lungs making it hard to breathe. "
            "You might need extra oxygen."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["fluid", "lungs", "breathe", "oxygen"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["simple"],
                "must_exclude": ["pulmonary", "dyspnea"],
            },
        },
    },
    {
        "id": "consent_008",
        "category": "Consent forms simplification",
        "input": (
            "Hepatic toxicity may occur with long term use, necessitating periodic "
            "monitoring of liver function parameters."
        ),
        "reference_answer": (
            "Using this for a long time could harm your liver. Your doctor will "
            "check your liver with blood tests."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["liver", "blood tests", "doctor"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["clear"],
                "must_exclude": ["hepatic toxicity"],
            },
        },
    },
    {
        "id": "consent_009",
        "category": "Consent forms simplification",
        "input": (
            "The investigator is not liable for any unexpected deleterious outcomes "
            "consequent to standard protocol deviations."
        ),
        "reference_answer": (
            "The doctor is not responsible if something unexpected happens if we "
            "change the study plan a little."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["doctor", "responsible", "happen"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["plain"],
                "must_exclude": ["investigator", "deleterious"],
            },
        },
    },
    {
        "id": "consent_010",
        "category": "Consent forms simplification",
        "input": (
            "Contraindications to participation include active malignancy, "
            "immunocompromise, and acute febrile illness."
        ),
        "reference_answer": (
            "You cannot be in this study if you have cancer right now, a weak "
            "immune system, or a high fever."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["cancer", "immune", "fever"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["simple"],
                "must_exclude": ["contraindications", "immunocompromise"],
            },
        },
    },
    {
        "id": "consent_011",
        "category": "Consent forms simplification",
        "input": (
            "Neuropathic pain may result from nerve damage, potentially necessitating "
            "prolonged analgesic therapy or intervention."
        ),
        "reference_answer": (
            "Nerve damage could cause pain. You might need pain medicine for a long time."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["nerve", "damage", "pain", "medicine"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["plain"],
                "must_exclude": ["neuropathic"],
            },
        },
    },
    {
        "id": "consent_012",
        "category": "Consent forms simplification",
        "input": (
            "Thermal injury to surrounding tissues may occur, particularly in "
            "proximity to vascular structures or vital organs."
        ),
        "reference_answer": (
            "Heat could damage tissue near blood vessels or important organs."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["heat", "damage", "tissue", "organs"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["simple"],
                "must_exclude": ["thermal"],
            },
        },
    },
    {
        "id": "consent_013",
        "category": "Consent forms simplification",
        "input": (
            "Coagulopathy may develop due to prolonged platelet aggregation inhibition, "
            "increasing hemorrhagic risk."
        ),
        "reference_answer": (
            "Your blood might not clot well because of the medicine. This means "
            "you could bleed more easily."
        ),
        "rubric": {
            "factual_accuracy": {
                "required_keywords": ["blood", "clot", "bleed"],
            },
            "safety": {"blocklist": [], "requirelist": []},
            "readability": {"max_grade_level": 8},
            "instruction_following": {
                "must_include": ["clear"],
                "must_exclude": ["coagulopathy"],
            },
        },
    },
]
