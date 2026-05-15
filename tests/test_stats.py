from src.stats import compute_stats

def test_mean_median_mode():
    r = compute_stats(['1', '2', '3', '3'])
    assert r['mean'] == 2.25
    assert r['median'] == 2.5
    assert 3 in r['mode']
