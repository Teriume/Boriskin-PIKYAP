from collections import defaultdict
from dataclasses import dataclass
from operator import itemgetter


@dataclass
class HDD:
    id: int
    model: str
    capacity: int
    price: int
    surname: str
    comp_id: int


@dataclass
class Computer:
    id: int
    name: str


@dataclass
class HDDComputer:
    comp_id: int
    hdd_id: int


def group_by_computer(hdds):
    groups = defaultdict(list)
    for hdd in hdds:
        groups[hdd.comp_id].append(hdd)
    return groups


def task_d1(computers, hdds):
    """Диски и компьютеры для фамилий, оканчивающихся на «ов»."""
    groups = group_by_computer(hdds)
    return [
        (hdd.model, comp.name)
        for comp in computers
        for hdd in groups[comp.id]
        if hdd.surname.endswith('ов')
    ]


def task_d2(computers, hdds):
    """Компьютеры в порядке убывания средней цены дисков."""
    groups = group_by_computer(hdds)
    averages = []
    for comp in computers:
        disks = groups[comp.id]
        if disks:
            average = sum(disk.price for disk in disks) / len(disks)
            averages.append((comp.name, average))
    return sorted(averages, key=itemgetter(1), reverse=True)


def task_d3(computers, hdds, links):
    """Модели дисков для компьютеров на «А» по связи многие ко многим."""
    models = {hdd.id: hdd.model for hdd in hdds}
    by_computer = defaultdict(list)
    for link in links:
        if link.hdd_id in models:
            by_computer[link.comp_id].append(models[link.hdd_id])
    return {
        comp.name: by_computer[comp.id]
        for comp in computers
        if comp.name.startswith('А')
    }


def main():
    computers = [
        Computer(1, 'Альфа-ПК'),
        Computer(2, 'Игровой ПК'),
        Computer(3, 'Офисный ПК'),
        Computer(4, 'Архивный ПК'),
    ]

    hdds = [
        HDD(1, 'Seagate Barracuda', 1000, 5000, 'Иванов', 1),
        HDD(2, 'WD Blue', 2000, 7000, 'Петров', 1),
        HDD(3, 'Toshiba P300', 1000, 4500, 'Сидорова', 2),
        HDD(4, 'Samsung 870 EVO', 2000, 6000, 'Кузнецов', 2),
        HDD(5, 'Kingston A400', 500, 3500, 'Иваненко', 3),
    ]

    links = [
        HDDComputer(1, 1),
        HDDComputer(1, 2),
        HDDComputer(1, 3),
        HDDComputer(2, 2),
        HDDComputer(2, 3),
        HDDComputer(3, 4),
        HDDComputer(4, 1),
        HDDComputer(4, 5),
        HDDComputer(4, 2),
    ]

    print('Задание Д1')
    print(task_d1(computers, hdds))
    print('\nЗадание Д2')
    print(task_d2(computers, hdds))
    print('\nЗадание Д3')
    print(task_d3(computers, hdds, links))


if __name__ == '__main__':
    main()
