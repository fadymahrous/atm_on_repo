from typing import Any
from atm.core.state import State

class ATM:
    def __init__(
        self,
        init_state: State,
        init_balance: int,
        password: str,
        transition_table: dict,
    ):
        self._state = init_state
        self._balance = init_balance
        self._password = password
        self._transition_table = transition_table

    def next(self, action: str, param: Any | None=None) -> tuple[bool, int | None]:
        try:
            for transition_action, check, next_state in self._transition_table[
                self._state
            ]:
                if action == transition_action:
                    passed, new_balance, res = check(
                        param, self._password, self._balance
                    )
                    if passed:
                        if new_balance:
                            self._balance = new_balance
                        self._state = next_state
                        return True, res
        except KeyError:
            pass
        return False, None
