class PreferenceManager:
    def __init__(self):
        self.preferences = {}

    def set(self, key: str, value):
        self.preferences[key] = value

    def get(self, key: str, default=None):
        return self.preferences.get(key, default)
