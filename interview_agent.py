from typing import Dict


class InterviewAgent:
    async def collect_requirements(self) -> Dict:
        """Interview the business owner to build structured requirements."""
        # TODO: use an LLM to ask follow-up questions.
        return {
            "product_type": "custom t-shirts",
            "quantity": 50,
            "materials": "100% cotton",
            "finish": "screen print",
            "delivery_timeline": "4 weeks",
            "budget_per_unit": 250,
            "location_preference": "India",
        }
