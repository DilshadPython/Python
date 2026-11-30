"""
Unit tests for Python 3.3 to 3.13 feature demonstrations.
"""

import unittest
from python_3_3.main_3_3 import main_generator, demo_ipaddress
from python_3_4.main_3_4 import Status, format_data
from python_3_5.main_3_5 import SimpleMatrix
from python_3_6.main_3_6 import Product, PluginBase
from python_3_7.main_3_7 import UserProfile
from python_3_8.main_3_8 import compute_area
from python_3_9.main_3_9 import process_scores
from python_3_10.main_3_10 import handle_event, Command
from python_3_11.main_3_11 import QueryBuilder, Environment
from python_3_12.main_3_12 import CustomHandler
from python_3_13.main_3_13 import is_str_list


class TestVersionDemos(unittest.TestCase):
    """Test suite covering Python 3.3 to 3.13 feature functions."""

    def test_python_3_3_generator(self) -> None:
        items = list(main_generator())
        self.assertIn("Python", items)
        self.assertIn("3.3", items)

    def test_python_3_4_enum_and_singledispatch(self) -> None:
        self.assertEqual(Status.RUNNING.name, "RUNNING")
        self.assertIn("Integer Format", format_data(1000))

    def test_python_3_5_matrix(self) -> None:
        m1 = SimpleMatrix([[1, 2], [3, 4]])
        m2 = SimpleMatrix([[5, 6], [7, 8]])
        res = m1 @ m2
        self.assertEqual(res.data, [[19, 22], [43, 50]])

    def test_python_3_6_product_and_plugin(self) -> None:
        prod = Product("laptop", 1000.0, 2)
        self.assertEqual(prod.summary(), "Product: Laptop | Total Value: $2,000.00")

    def test_python_3_7_dataclass(self) -> None:
        user = UserProfile(user_id=1, username="monika", email="monika@example.com")
        user.add_role("admin")
        self.assertIn("admin", user.roles)

    def test_python_3_8_positional_only(self) -> None:
        res = compute_area(10.0, 5.0)
        self.assertEqual(res, "50.00 sq_m")

    def test_python_3_9_builtin_generics(self) -> None:
        data = {"Alice": [100, 90]}
        res = process_scores(data)
        self.assertEqual(res, [("Alice", 95.0)])

    def test_python_3_10_pattern_matching(self) -> None:
        self.assertEqual(handle_event(200), "HTTP Success")
        cmd = Command(action="click", target="Button")
        self.assertEqual(handle_event(cmd), "UI Event: Clicked on Button")

    def test_python_3_11_self_type_and_strenum(self) -> None:
        sql = QueryBuilder().from_table("users").where("id = 1").build()
        self.assertEqual(sql, "SELECT * FROM users WHERE id = 1")
        self.assertEqual(Environment.PROD, "production")

    def test_python_3_12_override(self) -> None:
        handler = CustomHandler()
        self.assertEqual(handler.process(), "Custom sub-class handler execution")

    def test_python_3_13_typeis(self) -> None:
        self.assertTrue(is_str_list(["a", "b", "c"]))
        self.assertFalse(is_str_list([1, 2, 3]))


if __name__ == "__main__":
    unittest.main()
