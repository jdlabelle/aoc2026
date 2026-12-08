from day2 import find_distance

def test_distance():
      ex1 = 'roygbv'
      ex2 = 'vbgyor'
      ex3 = 'vvvvvv'

      d1 = find_distance(ex1)
      d2 = find_distance(ex2)
      d3 = find_distance(ex3)

      assert d1 == 11
      assert d2 == 30
      assert d3 == 35
