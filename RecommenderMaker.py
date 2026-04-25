'''
@author: Hannah Shin
'''
import RecommenderEngine

def makerecs(name, items, ratings, numUsers, top):
    '''
    This function calculates the top recommendations and returns a two-tuple consisting of two lists. 
    The first list is the top items rated by the rater called name (string).
    The second list is the top items not seen/rated by name (string)
    '''
    recs = RecommenderEngine.recommendations(name, items, ratings, numUsers)

    rated = []
    unrated = []

    for entry in recs:
        movie = entry[0]
        idx = items.index(movie)
        if ratings[name][idx] != 0:
            rated.append(entry)
        else:
            unrated.append(entry)
    return (rated[:top], unrated[:top])


if __name__ == '__main__':
    print (makerecs('student1367', ['127 Hours', 'The Godfather', '50 First Dates', 'A Beautiful Mind', 'A Nightmare on Elm Street', 'Alice in Wonderland', 'Anchorman: The Legend of Ron Burgundy', 'Austin Powers in Goldmember', 'Avatar', 'Black Swan'], {'student1367': [ 0, 3,-5, 0, 0, 1, 5, 1, 3, 0],
'student1046': [ 0, 0, 0, 3, 0, 0, 0, 0, 3, 5],
'student1206': [-5, 0, 1, 0, 3, 0, 5, 3, 3, 0],
'student1103': [-3, 3,-3, 5, 0, 0, 5, 3, 5, 5]}, 2, 3))
             



