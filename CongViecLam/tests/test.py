import unittest
from CongViecLam import dao

from CongViecLam.dao import auth_user


class TestDangNhap(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(auth_user("tien",678))


if __name__ == '__main__':
    unittest.main()