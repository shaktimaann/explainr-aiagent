from dataclasses import dataclass

@dataclass
class TaskResult:
    name: str
    prompt: str
    output: str
    word_count: int

@dataclass
class Task:
    name: str
    template: str
    max_words: int
    temperature: float = 0.2

    def build_prompt(self, concept: str) -> str:
        return self.template.replace("{{concept}}", concept).replace("{{max_words}}", str(self.max_words))
