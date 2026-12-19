import unittest

from rk2 import Computer, HDD, HDDComputer, task_d1, task_d2, task_d3


class TestRK2(unittest.TestCase):
    def setUp(self):
        self.computers = [
            Computer(1, 'Альфа'),
            Computer(2, 'Офис'),
            Computer(3, 'Архив'),
        ]
        self.hdds = [
            HDD(10, 'WD Blue', 1000, 4000, 'Иванов', 1),
            HDD(20, 'Toshiba', 2000, 6001, 'Иванова', 1),
            HDD(30, 'Seagate', 4000, 8000, 'Петров', 2),
        ]

    def test_d1_surname_suffix(self):
        result = task_d1(self.computers, self.hdds)
        self.assertEqual(result, [('WD Blue', 'Альфа'), ('Seagate', 'Офис')])

    def test_d2_average_descending(self):
        result = task_d2(self.computers, self.hdds)
        self.assertEqual(result, [('Офис', 8000.0), ('Альфа', 5000.5)])

    def test_d3_computer_prefix(self):
        links = [
            HDDComputer(1, 30),
            HDDComputer(1, 10),
            HDDComputer(2, 30),
        ]
        result = task_d3(self.computers, self.hdds, links)
        self.assertEqual(result, {'Альфа': ['Seagate', 'WD Blue'], 'Архив': []})


if __name__ == '__main__':
    unittest.main()
