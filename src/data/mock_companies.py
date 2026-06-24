from models.db_models import CompanyDB


MOCK_COMPANIES = [
    CompanyDB(
        id="7c0d8a79-5d3c-4b0d-8b0c-dc3dba9ed101",
        name="Northstar Dental",
        type="Dental Practice",
        known_facts={
            "budget_known": True,
            "budget_range": [3000, 7000],
            "uses_competitor": False,
            "competitor_name": None,
            "pain_points": [
                "Missed follow-ups from website leads",
                "Inconsistent front-desk lead response",
            ],
        },
    ),
    CompanyDB(
        id="1d4ac0af-c293-4ab1-85db-c7d0a81b9202",
        name="Riverbend HVAC",
        type="Home Services",
        known_facts={
            "budget_known": True,
            "budget_range": [5000, 12000],
            "uses_competitor": True,
            "competitor_name": "LeadBridge",
            "pain_points": [
                "Slow after-hours callbacks",
                "Dropped weekend inquiries",
            ],
        },
    ),
    CompanyDB(
        id="c64db2e5-02a4-43fd-9750-218f6afcc303",
        name="Peak Legal Group",
        type="Legal Services",
        known_facts={
            "budget_known": False,
            "budget_range": None,
            "uses_competitor": False,
            "competitor_name": None,
            "pain_points": [
                "Staff too busy to answer every lead",
                "Concern about adding another tool",
            ],
        },
    ),
    CompanyDB(
        id="f8fc93c2-17ab-45d8-a6f9-7bf59f8a8404",
        name="Summit Home Care",
        type="Healthcare",
        known_facts={
            "budget_known": True,
            "budget_range": [4000, 9000],
            "uses_competitor": False,
            "competitor_name": None,
            "pain_points": [
                "Delayed intake responses",
                "Needs proof before changing workflow",
            ],
        },
    ),
]
