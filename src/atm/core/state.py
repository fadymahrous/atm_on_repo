class State:
    def __init__(self):
        self._state = "UNAUTHORIZED"

    def toggle(self):
        self._state = "AUTHORIZED" if self._state == "UNAUTHORIZED" else "UNAUTHORIZED"
        return self

    def __hash__(self):
        return hash(self._state)

    def __eq__(self, other):
        return isinstance(other, State) and self._state == other._state

    def __repr__(self):
        return f"SessionState({self._state})"
