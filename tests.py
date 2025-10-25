import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


class TestFunctions(unittest.TestCase):
    def test_dir(self):
        result = get_files_info("calculator", ".")
        self.assertTrue("tests.py" in result)
        self.assertTrue("main.py" in result)
        self.assertTrue("is_dir=False" in result)
        self.assertTrue("is_dir=True" in result)

    def test_div_with_subdir(self):
        result = get_files_info("calculator", "pkg")
        self.assertTrue("render.py" in result)
        self.assertTrue("calculator.py" in result)

    def test_nonexistent_path(self):
        result = get_files_info("calculator", "/bin")
        self.assertTrue("Error:" in result)

    def test_out_of_scope_path(self):
        result = get_files_info("calculator", "../")
        self.assertTrue("Error:" in result)

    def test_read(self):
        result = get_file_content("calculator", "main.py")
        print(result)
        self.assertTrue("def main" in result)

    def test_read_two(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)
        self.assertTrue("def _apply_operator(self, operators, values)" in result)

    def test_error(self):
        result = get_file_content("calculator", "/bin/cat")
        print(result)
        self.assertTrue("Error:" in result)

    def test_error_two(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)
        self.assertTrue("Error:" in result)


if __name__ == "__main__":
    _ = unittest.main()
