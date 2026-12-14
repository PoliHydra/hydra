import numpy as np
import pytest

from gencoh import trapezoidal


@pytest.mark.parametrize(
    "d0,d1,df,t0,n01,n1f",
    [
        pytest.param(0.00075, 0.00975, 0.0157, 2600.0, 200, 200, id="ct-example"),
        pytest.param(0.00022, 0.0097, 0.015, 1000.0, 200, 200, id="tsl-example"),
        pytest.param(1.0, 4.0, 6.0, 1.0, 2, 1, id="minimum-sampling"),
    ],
)
def test_trapezoidal_traction_law(
    d0: float, d1: float, df: float, t0: float, n01: int, n1f: int
) -> None:
    delta, damage = trapezoidal(d0, d1, df, n01=n01, n1f=n1f)

    assert delta.ndim == 1
    assert delta.shape == damage.shape
    assert (delta[0], damage[0]) == (d0, 0.0)
    assert (delta[-1], damage[-1]) == (df, 1.0)
    assert np.all(np.diff(delta) > 0.0)
    assert np.all(np.diff(damage) > 0.0)
    np.testing.assert_array_equal(delta[-(n1f + 1) :], np.linspace(d1, df, n1f + 1))

    traction = (1.0 - damage) * (t0 / d0) * delta
    expected_traction = np.where(delta <= d1, t0, t0 * (df - delta) / (df - d1))
    np.testing.assert_allclose(traction, expected_traction, rtol=1e-12, atol=1e-12)


@pytest.mark.parametrize(
    "d1",
    [pytest.param(4.0, id="exact-duplicate"), pytest.param(4.000001, id="near-duplicate")],
)
def test_trapezoidal_merges_duplicate_plateau_points(d1: float) -> None:
    d0, df = 1.0, 6.0
    delta, damage = trapezoidal(d0, d1, df, n01=6, n1f=2)

    # Both plateau grids sample near delta=2. The other points are distinct.
    plateau = delta < d1
    plateau_delta, plateau_damage = delta[plateau], damage[plateau]
    np.testing.assert_allclose(plateau_delta, [1.0, 4.0 / 3.0, 2.0, 3.0], rtol=1e-6)
    np.testing.assert_allclose(plateau_damage, 1.0 - d0 / plateau_delta, rtol=1e-12)
