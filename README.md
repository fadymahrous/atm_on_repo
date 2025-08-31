# ATM State Machine Implementation

## Problem Description

You need to implement a state machine for an ATM (Automated Teller Machine) system. The ATM operates in two distinct states and supports various banking operations.

## System States

The ATM has two possible object states:
- **UNAUTHORIZED**: The initial state when no user is logged in
- **AUTHORIZED**: The state after a user successfully authenticates

## State Transitions and Actions

### From UNAUTHORIZED State:
- **login <password>**: Attempts to authenticate the user
  - If password matches the ATM's stored password, transition to AUTHORIZED
  - If password is incorrect, remain in UNAUTHORIZED

### From AUTHORIZED State:
- **logout**: Log out the current user and return to UNAUTHORIZED state
- **deposit <amount>**: Add the specified amount to the account balance
- **withdraw <amount>**: Subtract the specified amount from balance (only if sufficient funds)
- **balance**: Display the current account balance

## Implementation Requirements

### 1. Transition Table Structure
Create a `transition_table` dictionary where:
- Keys are **State objects** representing the current state
- Values are lists of possible transitions from that state
- Each transition is a tuple: `(action_name, checker_function, next_state)`

### 2. Checker Function Specification
Implement checker functions with this signature:
```python
def checker(action_param: Optional, atm_password: str, atm_current_balance: int) -> Tuple[bool, int, Optional]
```

**Parameters:**
- `action_param`: The parameter for the action (e.g., amount for deposit/withdraw, password for login)
- `atm_password`: The ATM's stored password
- `atm_current_balance`: Current balance in the account

**Return Values:**
The function returns a tuple containing:
1. `bool`: Whether the transition should be performed
2. `int`: The updated balance after the operation
3. `Optional`: Additional return value (used for balance inquiries)

### 3. Action Validation Rules

- **Login**: Only succeed if provided password matches the stored password
- **Deposit**: Always succeed with any positive amount
- **Withdraw**: Only succeed if the withdrawal amount ≤ current balance
- **Balance**: Always succeed and return current balance
- **Logout**: Always succeed

## ATM Class Structure

The ATM class is provided with the following structure:
```python
class ATM:
    def __init__(self, init_state: State, init_balance: int, password: str, transition_table: Dict):
        self._state = init_state
        self._balance = init_balance
        self._password = password
        self._transition_table = transition_table

    def next(self, action: Action, param: Optional) -> Tuple[bool, Optional]:
        try:
            for transition_action, check, next_state in self._transition_table[self._state]:
                if action == transition_action:
                    passed, new_balance, res = check(param, self._password, self._balance)
                    if passed:
                        if new_balance:
                            self._balance = new_balance
                        self._state = next_state
                        return True, res
        except KeyError:
            pass
        return False, None

```

## Input Format

Test cases will provide:
- Line 1: ATM password (string)
- Line 2: Initial balance (integer)
- Line 3: Number of actions to perform (integer)
- Following lines: Action requests in format "action_name parameter"

## Sample Test Case

**Input:**
```
hacker
10
8
withdraw 5
login foo
login hacker
withdraw 15
deposit 20
withdraw 15
balance
logout
```

**Expected Behavior:**
1. `withdraw 5` - Fails (unauthorized state)
2. `login foo` - Fails (wrong password)
3. `login hacker` - Succeeds (correct password, transitions to authorized)
4. `withdraw 15` - Fails (insufficient funds: balance is 10)
5. `deposit 20` - Succeeds (balance becomes 30)
6. `withdraw 15` - Succeeds (balance becomes 15)
7. `balance` - Returns 15
8. `logout` - Succeeds (returns to unauthorized state)

## Your Task

Complete the implementation by:
1. Defining the `transition_table` dictionary with appropriate state transitions
2. Implementing checker functions for each action type
3. Ensuring proper state management and balance tracking

The solution should handle all edge cases and maintain consistency between states and available operations.