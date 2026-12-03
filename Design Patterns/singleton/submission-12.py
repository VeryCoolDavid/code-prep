class Singleton:
    _val = None
    # In python consider this method as the 'getInstance'
    def __new__(cls):
        if cls._val is None:
            cls._val = super(Singleton, cls).__new__(cls)
        return cls._val
    def getValue(self) -> str:
        return self.value
    def setValue(self, value: str):
        self.value = value