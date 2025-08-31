from atm.core.transition import authorized,unauthorized,transition_table
import pytest

from atm.core.atm import ATM

def create_obj(init_balance:int, password:str):
    return ATM(init_state=unauthorized, init_balance=init_balance, password=password, transition_table=transition_table)

"""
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
"""

def test_operation_with_nologin():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('withdraw',10)
    assert not ok
    assert out is None

def test_operation_login():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','hacker')
    assert ok
    assert atm_obj._balance ==30

def test_operation_wrong_login():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','foo')
    assert not ok
    assert out is None

def test_operation_withdraw_success():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','hacker')
    ok,out=atm_obj.next('withdraw',10)
    assert ok
    assert atm_obj._balance ==20

def test_operation_withdraw_fail():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','hacker')
    ok,out=atm_obj.next('withdraw',31)
    assert not ok
    assert atm_obj._balance ==30

def test_operation_deposit():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','hacker')
    ok,out=atm_obj.next('deposit',20)
    assert ok
    assert atm_obj._balance ==50

def test_operation_deposit_nologin():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('deposit',20)
    assert not ok
    assert out is None

def test_operation_balance():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','hacker')
    ok,out=atm_obj.next('balance')
    assert ok
    assert out == 30

def test_operation_balance_nologin():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('balance')
    assert not ok
    assert out is None

def test_operation_logout():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('login','hacker')
    ok,out=atm_obj.next('logout')
    assert ok
    assert atm_obj._state == unauthorized

def test_operation_logout_nologin():
    atm_obj=create_obj(30,'hacker')
    ok,out=atm_obj.next('logout')
    assert not ok
    assert out is None

def test_operation_sequence():
    """Test the sequence from the comment block"""
    atm_obj=create_obj(10,'hacker')
    
    # withdraw 5 (should fail - not logged in)
    ok,out=atm_obj.next('withdraw',5)
    assert not ok
    assert out is None
    
    # login foo (should fail - wrong password)
    ok,out=atm_obj.next('login','foo')
    assert not ok
    assert out is None
    
    # login hacker (should succeed)
    ok,out=atm_obj.next('login','hacker')
    assert ok
    
    # withdraw 15 (should fail - insufficient funds)
    ok,out=atm_obj.next('withdraw',15)
    assert not ok
    assert atm_obj._balance == 10
    
    # deposit 20 (should succeed)
    ok,out=atm_obj.next('deposit',20)
    assert ok
    assert atm_obj._balance == 30
    
    # withdraw 15 (should succeed now)
    ok,out=atm_obj.next('withdraw',15)
    assert ok
    assert atm_obj._balance == 15
    
    # balance (should return 15)
    ok,out=atm_obj.next('balance')
    assert ok
    assert out == 15
    
    # logout (should succeed)
    ok,out=atm_obj.next('logout')
    assert ok
    assert atm_obj._state == unauthorized