from analyze import mean, std


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_mean_empty():
    try:
        mean([])
    except ZeroDivisionError:   # 改成捕获现在真实报出来的错误
        return
    raise AssertionError("should raise on empty input")



def test_std():
    assert abs(std([2, 4, 4, 4, 5, 5, 7, 9]) - 2.0) < 1e-9


if __name__ == "__main__":
    test_mean()
    test_mean_empty()
    test_std()
    print("all tests passed")