from asset_ia.product.hicp_pilot import SCREEN_DIGESTS, active_screen_digests_aligned


def test_active_screen_digests_aligned_empty_in_review_ok():
    key = next(iter(SCREEN_DIGESTS))
    assert active_screen_digests_aligned(
        {
            "in_review": [],
            "review_digests": {key: "0" * 64},
        }
    )


def test_active_screen_digests_aligned_requires_match_for_in_review():
    key = next(iter(SCREEN_DIGESTS))
    expected = SCREEN_DIGESTS[key]
    assert active_screen_digests_aligned(
        {
            "in_review": [key],
            "review_digests": {key: expected},
        }
    )
    assert not active_screen_digests_aligned(
        {
            "in_review": [key],
            "review_digests": {key: "0" * 64},
        }
    )