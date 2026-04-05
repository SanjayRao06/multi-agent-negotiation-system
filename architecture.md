# Architecture: Small-Batch Manufacturing Matchmaker

## Agents

### ScraperAgent
- Uses Tavily AI or marketplace scraping to discover manufacturers for a given product category.
- Filters by capabilities, location, minimum quantity, lead time, and product type.
- Produces a ranked list of manufacturer profiles.

### InterviewAgent
- Uses an LLM to ask the business owner clarifying questions.
- Collects structured requirements such as:
  - product type
  - quantity
  - materials/components
  - quality standards
  - delivery timeline
  - target price
- Converts the response into a standardized requirement schema.

### NegotiatorAgent
- Generates a professional outreach message for each candidate manufacturer.
- Can optionally follow up and track manufacturer replies.
- Evaluates responses to identify manufacturers open to small-batch orders.

## Workflow
1. InterviewAgent captures requirements from the business owner.
2. ScraperAgent discovers potential partners based on those specs.
3. NegotiatorAgent sends tailored inquiries and consolidates manufacturer responses.
4. The system returns a shortlist of small-batch-friendly suppliers.

## Integration Points
- LangGraph: orchestrates multi-agent workflows and manages negotiation state.
- Tavily AI: deep web searching and discovery for hard-to-find manufacturers.
- LLMs: question generation, response parsing, and outreach message creation.

## Future Enhancements
- Add a supplier rating system and reliability score.
- Add an adaptive agent that refines search criteria based on early negotiation outcomes.
- Add an end-user dashboard or chatbot interface.
