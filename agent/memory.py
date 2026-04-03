import json
from collections import defaultdict

class AgentMemory:
    """Vector-like memory for agent state"""
    
    def __init__(self):
        self.short_term = {}
        self.long_term = defaultdict(list)
    
    def set(self, key, value):
        self.short_term[key] = value
    
    def get(self, key, default=None):
        return self.short_term.get(key, default)
    
    def get_all(self):
        return {**self.short_term, "history": self.long_term}
    
    def add_to_history(self, event_type, data):
        self.long_term[event_type].append(data)