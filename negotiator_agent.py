from typing import Dict, List


class NegotiatorAgent:
    async def run_negotiation(self, requirements: Dict, manufacturers: List[Dict]) -> List[Dict]:
        """Perform outreach to a list of manufacturers."""
        results = []
        for manufacturer in manufacturers:
            results.append(
                {
                    "manufacturer": manufacturer["name"],
                    "status": "pending",
                    "message": self._draft_inquiry(requirements, manufacturer),
                }
            )
        return results

    def _draft_inquiry(self, requirements: Dict, manufacturer: Dict) -> str:
        return (
            f"Hello {manufacturer['name']},\n\n"
            f"We are a small business looking for a supplier for {requirements['quantity']} units of {requirements['product_type']} "
            f"with {requirements['materials']} and {requirements['finish']} finish. We need delivery in {requirements['delivery_timeline']} and are "
            f"budgeting around INR {requirements['budget_per_unit']} per unit. Please let us know if you can support a small-batch order.\n\n"
            "Thank you."
        )
