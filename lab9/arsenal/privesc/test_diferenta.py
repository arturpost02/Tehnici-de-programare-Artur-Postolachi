from arsenal.privesc.diferenta import cai_noi


def test_doar_ce_e_nou():
    assert cai_noi({"a", "b", "c"}, {"a", "b", "d"}) == {"c"}
