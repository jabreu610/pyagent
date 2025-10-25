import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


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
        self.assertTrue("def main" in result)

    def test_read_two(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        self.assertTrue("def _apply_operator(self, operators, values)" in result)

    def test_error(self):
        result = get_file_content("calculator", "/bin/cat")
        self.assertTrue("Error:" in result)

    def test_error_two(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        self.assertTrue("Error:" in result)

    def test_write_file(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        self.assertTrue("28 characters written" in result)

    def test_write_file_two(self):
        result = write_file(
            "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
        )
        self.assertTrue("26 characters written" in result)

    def test_write_file_error(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        self.assertTrue("Error:" in result)
        # run_python_file("calculator", "lorem.txt") (this should return an error)

    def test_run_script(self):
        result = run_python_file("calculator", "main.py")
        print(result)
        self.assertTrue("STDOUT:" in result)

    def test_run_script_with_args(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
        self.assertTrue('"result": 8' in result)

    def test_run_calc_tests(self):
        result = run_python_file("calculator", "tests.py")
        print(result)
        self.assertTrue("Ran 9 tests" in result)

    def test_script_error(self):
        result = run_python_file("calculator", "../main.py")
        print(result)
        self.assertTrue('Cannot execute "../main.py" as it is outside' in result)

    def test_script_error_not_found(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)
        self.assertTrue('File "nonexistent.py" not found' in result)

    def test_script_error_not_executable(self):
        result = run_python_file("calculator", "lorem.txt")
        print(result)
        self.assertTrue('"lorem.txt" is not a Python file.' in result)


if __name__ == "__main__":
    _ = unittest.main()
