'''
@author: Hannah Shin
'''

def getdata():
    '''
    This function reads data from a file and returns the data in the form of a two-tuple.
    The first element of the two-tuple is a list of strings, the second element is a 
    dictionary.
    '''
    movies = []
    ratings = {}
    f = open('data/movies.txt')
    for line in f:
        line = line.strip()
        studentID, movie, rating = line.split(',')

        if movie not in movies:
            movies.append(movie)

        if studentID not in ratings:
            ratings[studentID] = {}
        ratings[studentID][movie] = int(rating)
    items = sorted(movies)

    final_ratings = {}
    for studentID in ratings:
        rating_list = []
        for movie in items:
            if movie in ratings[studentID]:
                rating_list.append(ratings[studentID][movie])
            else:
                rating_list.append(0)
        final_ratings[studentID] = rating_list
    f.close()
    return (items, final_ratings)

if __name__ == '__main__':
    print(getdata())