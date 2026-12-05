from src.estimator import estimator


def test_estimator_returns_data():
    """The estimator should return the input data."""
    data = {"cases": 100, "population": 10000}
    result = estimator(data)
    assert result == data


def test_estimator_with_empty_dict():
    """The estimator should handle an empty dict."""
    result = estimator({})
    assert result == {}


def test_estimator_with_string():
    """The estimator should pass through string data."""
    result = estimator("hello")
    assert result == "hello"
