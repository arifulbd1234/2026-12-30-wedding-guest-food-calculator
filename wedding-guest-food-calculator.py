# Day 85 - 2026-12-30
# Wedding Guest Food Calculator
# Practical everyday tool: biye ba onusthan e kotojon guest
# asbe ar matha pichu khabar e koto khoroch, seta dile mot
# khabar er budget ber kore dey. Sathe extra guest er jonno
# buffer percent dile sei hisab o jog kore dey, jate hothat
# beshi manush ele khabar kom na pore. Poribar er onusthan
# er budget plan korte kaje lage.
# Matha pichu khoroch nijer menu onujayi dite hobe.

import argparse
import math


def wedding_food_cost(guest_count, cost_per_guest,
                      buffer_percent=0):
    """Guest songkhya ar matha pichu khoroch theke mot budget.

    guest_count: kotojon guest asbe bole mone hoy
    cost_per_guest: matha pichu khabar khoroch taka te
    buffer_percent: extra guest er jonno buffer, percent e
        (default 0)
    """
    if guest_count <= 0:
        raise ValueError("guest songkhya 0 er beshi hote hobe")
    if cost_per_guest < 0:
        raise ValueError("matha pichu khoroch negative hote parbe na")
    if buffer_percent < 0 or buffer_percent > 100:
        raise ValueError("buffer 0 theke 100 percent er moddhe hote hobe")

    # buffer shoho mot kotojon er khabar ready rakhte hobe
    planned_guests = math.ceil(round(
        guest_count * (1 + buffer_percent / 100), 9))
    return {
        "planned_guests": planned_guests,
        "total_food_cost": round(planned_guests * cost_per_guest, 2),
    }


def run_tests():
    # 200 guest, matha pichu 500 taka, buffer nai
    # mot khoroch 100000 taka
    r = wedding_food_cost(200, 500)
    assert r["planned_guests"] == 200, r
    assert r["total_food_cost"] == 100000.0, r
    # 200 guest er sathe 10% buffer mane 220 jon er khabar,
    # mot khoroch 110000 taka
    r = wedding_food_cost(200, 500, buffer_percent=10)
    assert r["planned_guests"] == 220, r
    assert r["total_food_cost"] == 110000.0, r
    # 101 guest e 10% buffer dile 111.1, upore round kore 112 jon
    r = wedding_food_cost(101, 400, buffer_percent=10)
    assert r["planned_guests"] == 112, r
    assert r["total_food_cost"] == 44800.0, r
    # vul input e error
    for bad in [(0, 500), (200, -500), (200, 500, -5),
                (200, 500, 150)]:
        try:
            wedding_food_cost(*bad)
            raise AssertionError("error asha uchit chilo: %s" % (bad,))
        except ValueError:
            pass
    print("Sob test pass koreche ✅")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Wedding Guest Food Calculator")
    parser.add_argument("--test", action="store_true", help="test chalao")
    args = parser.parse_args()
    if args.test:
        run_tests()
    else:
        # Example: 200 guest, matha pichu 500 taka
        print(wedding_food_cost(200, 500))
        # Example: 10% extra buffer shoho
        print(wedding_food_cost(200, 500, buffer_percent=10))
