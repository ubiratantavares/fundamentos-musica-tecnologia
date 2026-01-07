from abc import ABC, abstractmethod
from typing import List

class MusicalElement(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass

class Note(MusicalElement):
    def __init__(self, name: str, duration: float = 1.0):
        self.name = name
        self.duration = duration

    def get_name(self) -> str:
        return self.name

class Scale(MusicalElement):
    def __init__(self, root: Note, name: str, notes: List[Note]):
        self.root = root
        self.scale_name = name
        self.notes = notes

    def get_name(self) -> str:
        return f"{self.root.name} {self.scale_name}"

class Chord(MusicalElement):
    def __init__(self, root: Note, quality: str, notes: List[Note]):
        self.root = root
        self.quality = quality
        self.notes = notes

    def get_name(self) -> str:
        return f"{self.root.name}{self.quality}"

class LessonContent:
    def __init__(self, title: str, topics: List[str], footer: str):
        self.title = title
        self.topics = topics
        self.footer = footer
