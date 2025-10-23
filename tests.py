import unittest
from functions.get_files_info import get_files_info


class TestFunctions(unittest.TestCase):
    def test_dir(self):
        result = get_files_info("calculator", ".")
        print(result)
        self.assertTrue("tests.py" in result)
        self.assertTrue("main.py" in result)
        self.assertTrue("is_dir=False" in result)
        self.assertTrue("is_dir=True" in result)

    def test_div_with_subdir(self):
        result = get_files_info("calculator", "pkg")
        print(result)
        self.assertTrue("render.py" in result)
        self.assertTrue("calculator.py" in result)

    def test_nonexistent_path(self):
        result = get_files_info("calculator", "/bin")
        print(result)
        self.assertTrue("Error:" in result)

    def test_out_of_scope_path(self):
        result = get_files_info("calculator", "../")
        print(result)
        self.assertTrue("Error:" in result)


if __name__ == "__main__":
    unittest.main()
