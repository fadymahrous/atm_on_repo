

from atm.core.state import State

authorized = State()
unauthorized = State().toggle()

def checker_login(
    action_param: str | None, atm_password: str, atm_current_balance: int
) -> tuple[bool, int, int | None]:
    if action_param and isinstance(action_param, str):
        if action_param == atm_password:
            return True, atm_current_balance, None
        else:
            return False, atm_current_balance, None
    raise ValueError("Login action requires a string password parameter")


def checker_logout(
    action_param: str | None, atm_password: str, atm_current_balance: int
) -> tuple[bool, int, int | None]:
    return True, atm_current_balance, None


def checker_withdraw(
    action_param: str | None, atm_password: str, atm_current_balance: int
) -> tuple[bool, int, int | None]:
    if action_param and isinstance(action_param, int):
        if atm_current_balance >= int(action_param):
            return True, atm_current_balance - int(action_param), None
        else:
            return False, atm_current_balance, None
    raise ValueError("for withdraw you must pass an integer")


def checker_deposit(
    action_param: str | None, atm_password: str, atm_current_balance: int
) -> tuple[bool, int, int | None]:
    if action_param and isinstance(action_param, int):
        return True, atm_current_balance + int(action_param), None
    raise ValueError("for deposite you must pass an integer")


def checker_balance(
    action_param: str | None, atm_password: str, atm_current_balance: int
) -> tuple[bool, int, int | None]:
    return True, atm_current_balance, atm_current_balance


transition_table = {
    authorized: [
        ("logout", checker_logout, unauthorized),
        ("withdraw", checker_withdraw, authorized),
        ("deposit", checker_deposit, authorized),
        ("balance", checker_balance, authorized),
    ],
    unauthorized: [("login", checker_login, authorized)],
}

