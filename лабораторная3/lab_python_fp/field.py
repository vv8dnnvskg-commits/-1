def field(items, *args):
    assert len(args) > 0
    if len(args) == 1:
        key = args[0]
        for item in items:
            value = item.get(key)
            if value is not None:
                yield value
    else:
        for item in items:
            result = {key: item[key] for key in args if item.get(key) is not None}
            if result:
                yield result


if __name__ == '__main__':
    goods = [
        {'title': 'Класс', 'ФИО': 'Иванов Иван Иванович', 'Специальность':'Пилот'},
        {'title': 'Руководитель', 'ЗП': 530000, 'color': 'black'},
        {'title': None, 'ЗП': 150000, 'color': 'white'},
        {'title': None, 'ЗП': None, 'color': 'gray'},
    ]

    print(list(field(goods, 'title')))
    print(list(field(goods, 'title', 'ЗП')))