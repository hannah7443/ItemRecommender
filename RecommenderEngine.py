'''
@author: Hannah Shin
'''

def averages(items, ratings):
    '''
    This function calculates the average ratings for items.
    A two-tuple is returned, where the first element is a string and the second element is a float.
    '''
    avg_list = []
    for idx in range(len(items)):
        numerator = 0
        denom = 0
        for k, v in ratings.items():
            if v[idx] != 0:
                numerator += v[idx]
                denom += 1
        if denom == 0:
            avg_list.append(0.0)
        else:
            avg_list.append(float(numerator / denom))
    final_tuple_list = [(items[i], avg_list[i]) for i in range(len(items))]
    final_tuple_list.sort(key=lambda x: (-x[1], x[0]))
    return final_tuple_list


def similarities(name, ratings):
    '''
    This function calculates how similar the rater called name is to all other raters.
    A two-tuple is returned, where the first element is a string and the second element is an integer.
    '''
    final_list = []
    for entry in ratings.items():
        if entry[0] != name:
            dot_product = 0
            for num_idx in range(len(entry[1])):
                dot_product += entry[1][num_idx] * ratings[name][num_idx]
            final_list.append((entry[0], dot_product))
    final_list.sort(key=lambda x: (-x[1], x[0]))
    return final_list

def recommendations(name, items, ratings, numUsers):
    '''
    This function calculates the weighted average ratings and makes recommendations
    based on the parameters and weighted average. A two-tuple is returned, where
    the first element is a string and the second element is a float.
    '''
    similarities_list = similarities(name, ratings)
    newRatings = {}
    for entry in similarities_list[:numUsers]:
        weighted = []
        for num_idx in range(len(ratings[entry[0]])):
            weighted.append(entry[1] * ratings[entry[0]][num_idx])
        newRatings[entry[0]] = weighted
    return averages(items, newRatings)


if __name__ == '__main__':
    pass