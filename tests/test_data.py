from src.analysis import load_data

def test_index_prices_valid():
    x=load_data()
    assert len(x)==252 and x.shape[1]==5
    assert x.index.is_unique and x.gt(0).all().all()
