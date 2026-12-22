from day2 import find_distance, restructure_input

def test_distance_d1():
    ex1 = 'roygbv'
    ex2 = 'vbgyor'
    ex3 = 'vvvvvv'

    d1 = find_distance(ex1)
    d2 = find_distance(ex2)
    d3 = find_distance(ex3)

    assert d1 == 11
    assert d2 == 30
    assert d3 == 35

def test_distance_d2():
    ex1 = 'vrvbvg'
    ex2 = 'groovyyoyo'
    ex3 = 'roygbvroygbvroygbv'

    d1 = find_distance(restructure_input(ex1))
    d2 = find_distance(restructure_input(ex2))
    d3 = find_distance(restructure_input(ex3))

    assert d1 == 33
    assert d2 == 55
    assert d3 == 103
