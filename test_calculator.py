from calculator import main, add, subtract, multiply, divide, CircleArea
from batch_calculator import process_calculation

def test_add():
	assert add(2, 3) == 5

def test_divide():
	assert divide(6, 2) == 3

def test_subtract():
	assert subtract(5, 3) == 2

def test_multiply():
	assert multiply(4, 3) == 12
	assert multiply(4, -2) == -8
	assert multiply(5, 0.2) == 1
def test_divide_uneven():
	# Arrange
	a, b = 5, 2
	# Act
	result = divide(a, b)
	#Assert
	assert result == 2.5

def test_circleArea():
	assert CircleArea(-4) == "Error"

def test_white_space():
	assert process_calculation("add", " ", "3") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("add", "3", " ") == ("ERROR", "", "INVALID_NUMBER")
