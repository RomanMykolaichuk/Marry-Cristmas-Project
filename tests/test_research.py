"""Check calculation correctness and invalid data without a protocol."""
import pytest

from reference import research


@pytest.mark.parametrize("group,expected", [("A", 22.0), ("B", 7.8)])
def test_learning_gain(group, expected):
    assert research.calculate_learning_gain(group)["mean_gain"] == pytest.approx(expected)


def test_records():
    result = research.get_group_data("A")
    assert result["count"] == 5
    assert all(row["group"] == "A" for row in result["records"])
    assert result["records"][0] == {"id": 1, "group": "A", "pre_test": 45, "post_test": 68}


def test_comparison():
    assert research.compare_groups("A", "B")["difference"] == pytest.approx(14.2)
    assert research.compare_groups("B", "A")["difference"] == pytest.approx(-14.2)


@pytest.mark.parametrize("group", ["C", "", "../private", "a"])
def test_invalid_group(group):
    with pytest.raises(research.ResearchError, match="Unknown group"):
        research.get_group_data(group)


def test_same_group():
    with pytest.raises(research.ResearchError, match="different"):
        research.compare_groups("A", "A")


def test_empty_dataset(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("id,group,pre_test,post_test\n", encoding="utf-8")
    with pytest.raises(research.ResearchError, match="empty"):
        research.load_records(path)


@pytest.mark.parametrize("rows", [
    "1,A,10,101\n", "1,A,10,20\n1,B,10,20\n", "1,C,10,20\n",
    "1,A,no,20\n", "1,A,10\n", "1,A,10,20,extra\n",
])
def test_malformed_dataset(tmp_path, rows):
    path = tmp_path / "bad.csv"
    path.write_text("id,group,pre_test,post_test\n" + rows, encoding="utf-8")
    with pytest.raises(research.ResearchError):
        research.load_records(path)


def test_missing_dataset(tmp_path):
    with pytest.raises(research.ResearchError, match="could not be read"):
        research.load_records(tmp_path / "missing.csv")


def test_missing_group():
    with pytest.raises(research.ResearchError, match="No records"):
        research.select_group("B", [{"group": "A"}])
