from src.data_generator import generate_data
from src.reconciler import Reconciler

def test_all():
    t, s = generate_data()
    r = Reconciler(t, s)

    assert len(r.find_duplicates()) > 0
    assert len(r.find_rounding_issues()) > 0
    assert len(r.find_cross_month()) > 0
    assert len(r.find_invalid_refunds()) > 0

    print("All tests passed!")

if __name__ == "__main__":
    test_all()