class EmployeeDirectory:
    def __init__(self):
        self.employees = []

    def load_data(self):
        try:
            with open('employees.txt', 'r') as file:
                self.employees = [line.strip() for line in file if line.strip()]
        except FileNotFoundError:
            raise

    def search_by_letter(self, ch):
        if not isinstance(ch, str) or len(ch) != 1 or not ch.isalpha():
            raise ValueError
        return [name for name in self.employees if name.startswith(ch)]

if __name__ == '__main__':
    directory = EmployeeDirectory()
    try:
        directory.load_data()
    except FileNotFoundError:
        print('File Not Found')
    else:
        search_key = input().strip()
        try:
            matches = directory.search_by_letter(search_key)
        except ValueError:
            print('Invalid Input')
        else:
            if not matches:
                print('No Match')
            else:
                for name in matches:
                    print(name)
