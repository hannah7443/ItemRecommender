'''
@author: Hannah Shin
'''


def getdata():
    '''
    This function reads data from a file and returns the data in the form of a two-tuple.
    The first element of the two-tuple is a list of strings, the second element is a 
    dictionary.
    '''
    books = []
    ratings = {}
    first_line = True
    f = open('data/books.txt')
    for line in f:
        parts = line.split(',')
        studentID = parts[0]
        rating_list = []
        for i in range(1, len(parts), 2):
            if first_line:
                books.append(parts[i])
            rating_list.append(int(parts[i+1]))

        ratings[studentID] = rating_list
        first_line = False
    f.close()
    return (books, ratings)
if __name__ == '__main__':
    print(getdata())

