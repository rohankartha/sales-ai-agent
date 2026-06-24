from models.db_models import PersonDB


MOCK_PEOPLE = [
    PersonDB(
        id="lead-001",
        name="Maya Chen",
        role="Operations Manager",
        company_id="7c0d8a79-5d3c-4b0d-8b0c-dc3dba9ed101",
        traits=[
            "analytical",
            "process-oriented",
            "practical",
        ],
        likely_objections=[
            "price",
            "integration",
        ],
        success_condition="Show measurable ROI and minimal workflow disruption.",
    ),
    PersonDB(
        id="lead-002",
        name="Luis Ortega",
        role="Owner",
        company_id="1d4ac0af-c293-4ab1-85db-c7d0a81b9202",
        traits=[
            "direct",
            "results-driven",
            "busy",
        ],
        likely_objections=[
            "integration",
            "timing",
        ],
        success_condition="Demonstrate a fast rollout that improves response times quickly.",
    ),
    PersonDB(
        id="lead-003",
        name="Anika Patel",
        role="Office Administrator",
        company_id="c64db2e5-02a4-43fd-9750-218f6afcc303",
        traits=[
            "cautious",
            "organized",
            "time-constrained",
        ],
        likely_objections=[
            "timing",
            "no_need",
        ],
        success_condition="Make the first phase feel lightweight and easy for staff to adopt.",
    ),
    PersonDB(
        id="lead-004",
        name="Jordan Bell",
        role="Growth Director",
        company_id="f8fc93c2-17ab-45d8-a6f9-7bf59f8a8404",
        traits=[
            "growth-minded",
            "skeptical",
            "metrics-focused",
        ],
        likely_objections=[
            "trust",
            "price",
        ],
        success_condition="Provide proof, a pilot structure, and clear success metrics.",
    ),
]
