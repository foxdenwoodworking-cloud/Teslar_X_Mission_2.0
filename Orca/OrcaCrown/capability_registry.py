class CapabilityRegistry:
    def __init__(self):
        self.capabilities = {}

    def register(self, name, func):
        self.capabilities[name] = func

    def get(self, name):
        return self.capabilities.get(name)
