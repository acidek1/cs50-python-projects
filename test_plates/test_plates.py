import plates
import string
def test_isvalid():
    assert plates.is_valid("HELLO") == True
def test_isvalid_length():
    assert plates.is_valid("Hello World") == False
def test_isvalid_alphabetical():
    assert plates.is_valid("hello") == True
def test_isvalid_numberplacement():
    assert plates.is_valid("AAA22A") == False
def test_isvalid_zeroplacement():
    assert plates.is_valid("CS05") == False
def test_isvalid_lengthchecks():
    assert plates.is_valid("HELLLLLLLLLO") == False
def test_isvalid_alphabetical2():
    assert plates.is_valid("123AAA") == False
    assert plates.is_valid("AAA11A") == False
    assert plates.is_valid("AAA11") == True
    assert plates.is_valid(".!<") == False
    assert plates.is_valid("ABCDEFABC") == False
    assert plates.is_valid("BACBAC") == True
    assert plates.is_valid('ir0.1') == False
    assert plates.is_valid('gt!') == False
    assert plates.is_valid('ama2on') == False
    assert plates.is_valid('g00gle') == False
    assert plates.is_valid('ipho123') == False
    assert plates.is_valid('van123') == True
    assert plates.is_valid('a') == False
    assert plates.is_valid('ab') == True
    assert plates.is_valid('a123') == False
    assert plates.is_valid('z2') == False
