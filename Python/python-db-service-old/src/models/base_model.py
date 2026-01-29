class BaseModel:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def save(self):
        raise NotImplementedError("Save method must be implemented in subclasses.")

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def delete(self):
        raise NotImplementedError("Delete method must be implemented in subclasses.")