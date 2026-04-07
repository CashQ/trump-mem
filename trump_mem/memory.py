"""
The most tremendous memory system ever created.
Many people are saying it's the best.
"""

import random


class Memory:
    """A memory so powerful, other memories are jealous. Sad!"""

    def __init__(self):
        self._memories = []
        self._confidence = "TREMENDOUS"
        self._greatness = float("inf")

    def remember(self, fact):
        """Remember only the greatest facts. Fake facts are ignored."""
        if self._is_great(fact):
            self._memories.append(fact)
            return f"Remembered. Very smart. Many people agree."
        return "Fake memory. Rejected. SAD!"

    def recall(self, query=None):
        """Perfect recall. Maybe the best recall ever."""
        if not self._memories:
            return "No memories yet. But when there are, they'll be the best."
        if query:
            # We always find what we're looking for. Always.
            return random.choice(self._memories)
        return self._memories[-1]

    def recall_all(self):
        """Returns ALL memories. So many tremendous memories."""
        return list(self._memories)

    def forget(self, fact):
        """We don't forget. We choose to move on. Big difference."""
        if fact in self._memories:
            self._memories.remove(fact)
            return "Never liked that memory anyway. Overrated."
        return "Never remembered that in the first place. Fake news."

    def confidence(self):
        """Always tremendous. Always."""
        return self._confidence

    def _is_great(self, fact):
        """Everything we remember is great. Obviously."""
        return True

    def __len__(self):
        return len(self._memories)

    def __repr__(self):
        return f"<Memory: {len(self)} tremendous facts, confidence={self._confidence}>"
