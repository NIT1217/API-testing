import pytest
from loan.logic import is_eligible_for_loan



# in terminal the Greedot means - each testcase  has been pased.
def test_eligible_user():
    #it is used to check if a conditon is true or not if it is false than assertingerror will occure
    assert is_eligible_for_loan(60000,25,'employed')==True
    
def test_underage_user():
    assert is_eligible_for_loan(60000,13,'employed')==False
    

def test_low_income():
    assert is_eligible_for_loan(12333,67,'employed')==False
    
def test_unemployed_user():
    assert is_eligible_for_loan(1233333,34,'Unemployed')==False
    

def test_boundary_values():
    assert is_eligible_for_loan(50000,21,'employed')==True
    


    
    
