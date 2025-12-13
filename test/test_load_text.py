# mech to load function in for test?
# in r, you can source that file and run top to bottom
# python has import statement. if file sep function, then have accces to all those functions
import sys
import os

# add scripts for it to find the path. like trying to load dataset in a specific path of folder.  if doesn't see
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from scripts.wordcount import load_text
# if failing. find of have package, and lod this function... module scripts not found. so couple additional lines

def test_test_load_text():
    text = load_text("test/example.txt")

    print(text)
    assert text == ["hello"]
    # .py only looks for those files that begin with test_

def test_example():
    assert 3 + 3 == 6
    # nothing to do with code... but becasue test_ in a .py test_, in a folder in test

def test_fail():
    assert False
    # it doesn't just exit out if something fails, just keeps track of it

# doesn't get picked up as test becasue not test_
def hello():
    assert True