from day1 import solve_commons

def test_common():
    nums = [
            57,
            57,
            55,
            57,
            76,
            78,
            57,
            45,
            43,
            78,
            43,
            76,
            43,
            78,
            57,
            45,
            57,
            76,
            43,
            43,
            76
            ]

    top_three = solve_commons(nums)
    print(top_three)

    assert top_three == 186276
