"""EU upgrade for uav-core-eu (fork of ArduPilot/ardupilot, GPL-3.0).

Mission sanity checks an operator runs before a BVLOS flight in the EU:
geofence radius, endurance from battery, and the 120 m ceiling rule.

GPL-3.0: this fork stays open. Run: python3 verify.py
"""
import math
import unittest

EARTH_R_M = 6371000.0
EU_CEILING_M = 120.0


def haversine_m(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_R_M * math.asin(math.sqrt(a))


def inside_geofence(center, point, radius_m):
    return haversine_m(center[0], center[1], point[0], point[1]) <= radius_m


def endurance_min(battery_mah, usable_pct, current_a):
    """Minutes of flight at a steady draw. usable_pct is 0-100."""
    usable_mah = battery_mah * usable_pct / 100.0
    return usable_mah / (current_a * 1000.0) * 60.0


def ceiling_ok(alt_m):
    """EASA open category limit for a drone in the EU."""
    return 0 <= alt_m <= EU_CEILING_M


class TestVerify(unittest.TestCase):
    def test_one_degree_latitude(self):
        d = haversine_m(25.0, 55.0, 26.0, 55.0)
        self.assertAlmostEqual(d, 111195, delta=50)

    def test_geofence(self):
        center = (25.0, 55.0)
        self.assertTrue(inside_geofence(center, (25.001, 55.0), 500))
        self.assertFalse(inside_geofence(center, (25.01, 55.0), 500))

    def test_endurance(self):
        self.assertAlmostEqual(endurance_min(5000, 80, 20), 12.0, places=2)
        with self.assertRaises(ZeroDivisionError):
            endurance_min(5000, 80, 0)

    def test_ceiling(self):
        self.assertTrue(ceiling_ok(120))
        self.assertFalse(ceiling_ok(121))
        self.assertFalse(ceiling_ok(-1))


if __name__ == "__main__":
    print("endurance 5000 mAh 80 pct at 20 A:", round(endurance_min(5000, 80, 20), 1), "min")
    print("120 m ceiling ok:", ceiling_ok(120))
    unittest.main(verbosity=2)
