import pytest
import pandas as pd
from app import calculate_fare_stats


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        'Sex': ['male', 'female', 'male', 'female', 'male'],
        'Fare': [10, 20, 30, 40, 50]
    })


def test_min_fare(sample_df):
    male, female = calculate_fare_stats(sample_df, 'min')
    assert male == 10
    assert female == 20


def test_max_fare(sample_df):
    male, female = calculate_fare_stats(sample_df, 'max')
    assert male == 50
    assert female == 40


def test_mean_fare(sample_df):
    male, female = calculate_fare_stats(sample_df, 'mean')
    assert male == pytest.approx((10 + 30 + 50) / 3)
    assert female == pytest.approx((20 + 40) / 2)


def test_invalid_func_raises(sample_df):
    with pytest.raises(ValueError):
        calculate_fare_stats(sample_df, 'median')
