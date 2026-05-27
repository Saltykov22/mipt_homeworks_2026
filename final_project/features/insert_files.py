from final_project.checkers.check_path import check_path, check_size


def validate_file_size(path: str) -> None:
    check_path(path)
    check_size(path)


def insert_files(income: str) -> str:
    insertion_left = income.find('@::')
    while insertion_left != -1:
        insertion_right = income[insertion_left + 3 :].find('::')

        if insertion_right == -1:
            raise ValueError('File insertion marker is not closed')

        insertion_right += insertion_left + 3

        path = income[insertion_left + 3 : insertion_right]

        if not path:
            raise ValueError('Empty file path')

        validate_file_size(path)

        with open(path, 'r', encoding='utf-8') as file:
            content = file.read()

        income = income[:insertion_left] + '\n' + content + '\n' + income[insertion_right + 2 :]
        insertion_left = income.find('@::')
    return income
