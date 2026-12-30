import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/account-executive-agent/scripts"
spec = importlib.util.spec_from_file_location("price_trade", S / "price_trade.py")
pt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pt)


def run(trades=None, **over):
    v = {"list": "2400", "floor": "1900", "cost": "400", "ask": "1700", **over}
    argv = [x for k in v for x in ("--" + k, v[k])]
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
