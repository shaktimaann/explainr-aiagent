from .tasks import Task, TaskResult
from typing import Optional
from utils.llm_client import get_client


class BaseAgent:
    def __init__(self, task: Task):
        self.task = task
        self.client = get_client()

    def run(self, concept: str) -> TaskResult:
        prompt = self.task.build_prompt(concept)
        # conservative token estimate: 1 word ~ 1 token for short prompts
        max_tokens = min(1024, int(self.task.max_words * 3))
        raw = self.client.completion(prompt=prompt, max_tokens=max_tokens, temperature=self.task.temperature)
        words = len(raw.split())
        # Enforce max word limit in case model ignores instruction
        words_limited = " ".join(raw.split()[: self.task.max_words])
        final_output = words_limited if words > self.task.max_words else raw
        return TaskResult(name=self.task.name, prompt=prompt, output=final_output.strip(), word_count=len(final_output.split()))


def create_simplifier_agent() -> BaseAgent:
    template = (
        "You are SimplifierAgent.\n"
        "Task: Explain the concept to a 5-year-old in extremely simple terms.\n"
        "Rules: No jargon. Use very simple metaphors and plain language. Max {{max_words}} words.\n"
        "Concept: {{concept}}\n"
        "Output:"
    )
    task = Task(name="Simplifier", template=template, max_words=100, temperature=0.1)
    return BaseAgent(task)


def create_intermediate_agent() -> BaseAgent:
    template = (
        "You are IntermediateAgent.\n"
        "Task: Explain the concept to a school student with relatable analogies and mild technical detail.\n"
        "Rules: Clear structure, short paragraphs, no deep math. Use real-world examples. Max {{max_words}} words.\n"
        "Concept: {{concept}}\n"
        "Output:" 
    )
    task = Task(name="Intermediate", template=template, max_words=150, temperature=0.15)
    return BaseAgent(task)


def create_technical_agent() -> BaseAgent:
    template = (
        "You are TechnicalAgent.\n"
        "Task: Explain the concept to a college student with accurate technical terminology, structure, and short examples.\n"
        "Rules: Use precise terms, add small example or steps, include structure and short definitions. Max {{max_words}} words.\n"
        "Concept: {{concept}}\n"
        "Output:" 
    )
    task = Task(name="Technical", template=template, max_words=250, temperature=0.2)
    return BaseAgent(task)
