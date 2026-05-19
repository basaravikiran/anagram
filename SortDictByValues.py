def sort_dict_by_values(d, reverse=False):
    return dict(sorted(d.items(), key=lambda item: (item[1], item[0]), reverse=reverse))


if __name__ == '__main__':
    sample = {'apple': 3, 'banana': 1, 'cherry': 2, 'date': 1}

    ascending = sort_dict_by_values(sample)
    descending = sort_dict_by_values(sample, reverse=True)

    print('Ascending:')
    for k, v in ascending.items():
        print(f'{k}: {v}')

    print('\nDescending:')
    for k, v in descending.items():
        print(f'{k}: {v}')
