class NotFoundException(Exception):
    """Exceção lançada quando um recurso não é encontrado"""
    
    def __init__(self, message="Resource not found"):
        self.message = message
        super().__init__(self.message)

    def __repr__(self):
        return f"NotFoundException(message={self.message})"
