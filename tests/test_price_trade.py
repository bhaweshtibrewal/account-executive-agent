import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/account-executive-agent/scripts"
spec = importlib.util.spec_from_file_location("price_trade", S / "price_trade.py")
pt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pt)


def run(trades=None, bundled=False, **over):
    v = {"list": "2400", "floor": "1900", "cost": "400", "ask": "1700", **over}
    argv = [x for k in v for x in ("--" + k, v[k])] + (["--trades", str(S / "trades.csv")] if bundled else [])
    out, err = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        if trades is not None:
            p = pathlib.Path(tmp, "t.csv")
            p.write_text(trades, encoding="utf-8")
            argv += ["--trades", str(p)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = pt.main(argv)
    return rc, out.getvalue(), err.getvalue()


def test_worked_example_numbers():
    rc, out, _ = run((S / "trades.csv").read_text(encoding="utf-8"))
    assert rc == 0
    for text in ("29.2% off", "from 2,000 to 1,300", "16 deals", "Below your floor", "2,040", "1,920", "1,800"):
        assert text in out, text
    assert out.index("1,800") > out.index("SMALL YESES")
    offers = [l.split()[:2] for l in out.splitlines() if l[:3] == "   " and l.split() and l.split()[0][0].isdigit() and "left" not in l]
    assert offers[:3] == [["2,280", "2,180"], ["2,040", "2,050"], ["2,040", "2,050"]], offers
    assert "list price 2,000, your floor 1,500, their ask 1,300" in out and "1,700         1,550  Smaller package" in out


def test_empty_file_is_an_error():
    for text in ("", "trade,percent_off,you_get\n"):
        rc, out, err = run(text)
        assert rc == 1 and out == "" and "no trades" in err


def test_one_row():
    rc, out, _ = run("trade,percent_off,you_get\nPay up front,10,cash now\n")
    assert rc == 0 and "2,160" in out and "SMALL YESES" not in out


def test_comma_and_quote_in_a_field():
    rc, out, _ = run('trade,percent_off,you_get\n"Quote, with a ""name""",5,"proof, in writing"\n')
    assert rc == 0 and 'Quote, with a "name"' in out and "proof, in writing" in out


def test_thousands_and_decimals():
    rc, out, _ = run(list="$1,234.50", floor="1,000", cost="0", ask="1,100")
    assert rc == 0 and "1,234.50" in out and "10.9% off" in out


def test_dates_and_ambiguous_numbers_are_refused():
    for bad in ("31/12/2026", "2026-12-31", "1.234,50", "-5", ""):
        rc, out, err = run(ask=bad)
        assert rc == 1 and out == "" and "cannot read" in err, bad


def test_missing_column_is_named():
    rc, _, err = run("trade,you_get\nPay up front,cash\n")
    assert rc == 1 and "'percent_off'" in err


def test_a_cut_with_nothing_back_is_refused():
    rc, _, err = run("trade,percent_off,you_get\nBe nice,10,\n")
    assert rc == 1 and "not a trade" in err


def test_a_price_under_cost_never_looks_fine():
    rc, out, _ = run(ask="300")
    assert rc == 0 and "lose money on every one" in out


W = "trade,percent_off,you_get,worth_to_you,own_price,saved_cost\n"


def test_the_best_offer_is_a_sum_and_not_the_highest_price():
    rc, out, _ = run(W + 'Small favour,2,a thank you,,,\nCase study,10,proof,"1,000",,\n')
    assert rc == 0 and out.index("Case study") < out.index("Small favour")
    assert "Counted as worth nothing, because worth_to_you is empty: Small favour" in out


def test_a_small_package_that_leaves_too_little_is_named():
    rc, out, _ = run(W + "Tiny,,less work,,900,100\n")
    assert rc == 0 and "NOT THIS  Tiny at 900 leaves 600" in out and "nothing: every trade" in out
    assert run(W + "Tiny,,less work,,900,500\n")[0] == 1  # saves more than the deal costs
    assert run(W + "Tiny,10,less work,,900,100\n")[0] == 1  # a percentage and a price
    assert run(W + "Tiny,,less work,soon,900,100\n")[0] == 1


def test_a_file_without_the_new_columns_still_works():
    rc, out, _ = run("trade,percent_off,you_get\nPay up front,10,cash now\nTerm,15,a year\n")
    assert rc == 0 and out.index("Pay up front") < out.index("Term")


# A blind reader of 2026-12-31: the bundled trades on a 1,500 deal offered a "smaller package" at 1,700 as the best offer.
def test_a_smaller_package_never_costs_more_than_the_full_one():
    for price in ("1500", "1700"):
        rc, out, _ = run(bundled=True, list=price, floor="1200", cost="300", ask="1100")
        offers = out.split("YOU CAN OFFER")[1].split("NOT THIS")[0]
        assert rc == 0 and "Smaller package" not in offers and "1,700" not in offers, out
        assert f"NOT THIS  Smaller package: no set-up day and no calls at 1,700 is not below the {int(price):,} of the full deal" in out, out
    rc, out, _ = run(W + "Tiny,,less work,,2400,100\nTerm,10,a year,,,\n")
    assert rc == 0 and "NOT THIS  Tiny at 2,400 is not below" in out and "2,160" in out, out


def test_the_numbers_of_the_sample_are_named_on_another_deal():
    assert "for a deal of 2,400" in run(bundled=True, list="1500", floor="1200", cost="300", ask="1100")[1]
    assert "for a deal of" not in run(bundled=True)[1]
    assert "for a deal of" not in run(W + "Term,10,a year,,,\n", list="1500", floor="1200", cost="300", ask="1100")[1]
