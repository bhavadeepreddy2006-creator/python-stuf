# class WordAnalyzer:
#     def __init__(self):
#         self.words = []
    
#     def load_words(self, query):
#         try:
#             with open(query) as file:
#                 i = file.read()
#                 for i in file:
#                     word = i.strip()
#                     if word:  # Ignore empty lines
#                         self.words.append(word)
#         except FileNotFoundError:
#             print("Error: words.txt file not found.")
    
#     def frequency(self, word):
#         if not isinstance(word, str):
#             print("Invalid Query")
#             return 0
#         return self.words.count(word)


# # Main program
# query = input()
# analyzer = WordAnalyzer()
# analyzer.load_words(query)

# try:
#     if not isinstance(query, str):
#         print("Invalid Query")
#     else:
#         frequency = analyzer.frequency(query)
#         print(frequency)
# except Exception as e:
#     print("Invalid Query")


'''             OR              '''


class WordAnalyzer:
    def __init__(self):
        self.words = []

    def load_words(self, filename='words.txt'):
        try:
            with open(filename) as file:
                for line in file:
                    word = line.strip()
                    if word:
                        self.words.append(word)
        except FileNotFoundError:
            raise

    def get_frequency(self, word):
        if not isinstance(word, str):
            raise ValueError('Invalid Query')
        return self.words.count(word)


# if __name__ == '__main__':
query = input()
analyzer = WordAnalyzer()
try:
    analyzer.load_words('words.txt')
except FileNotFoundError:
    print('Error: words.txt file not found.')
else:
    try:
        if not isinstance(query, str):
            print('Invalid Query')
        else:
            print(analyzer.get_frequency(query))
    except Exception:
        print('Invalid Query')
