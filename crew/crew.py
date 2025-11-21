from .agents import create_simplifier_agent, create_intermediate_agent, create_technical_agent
from .tasks import TaskResult
from typing import Dict

class Crew:
    """Orchestrates the three agents sequentially."""
    def __init__(self):
        self.simplifier = create_simplifier_agent()
        self.intermediate = create_intermediate_agent()
        self.technical = create_technical_agent()

    def explain(self, concept: str) -> Dict[str, TaskResult]:
        results: Dict[str, TaskResult] = {}
        # Run sequentially per requirements
        results['eli5'] = self.simplifier.run(concept)
        results['intermediate'] = self.intermediate.run(concept)
        results['technical'] = self.technical.run(concept)
        return results

# convenience
_default_crew: Crew | None = None

def get_default_crew() -> Crew:
    global _default_crew
    if _default_crew is None:
        _default_crew = Crew()
    return _default_crew
