'''
@author: Hannah Shin
'''

import SmallDukeEatsReader
import RecommenderEngine


def driver():
    
    (items,ratings) = SmallDukeEatsReader.getdata()

    avg = RecommenderEngine.averages(items, ratings)
    expected_avg = [('DivinityCafe', 4.0), ('TheCommons', 3.0), ('Tandoor', 2.4285714285714284), ('IlForno', 1.8),
    ('FarmStead', 1.4), ('LoopPizzaGrill', 1.0), ('TheSkillet', 0.0), ('PandaExpress', -0.2),
    ('McDonalds', -0.3333333333333333)]

    averages_correct = True
    for i in range(len(expected_avg)):
        if avg[i][0] != expected_avg[i][0] or abs(avg[i][1] - expected_avg[i][1]) > 0.001:
            averages_correct = False
    if averages_correct:
        print("averages works")
    else:
        print("averages fails")

    expected_sim = [('Wei', 1), ('Sly one', -1), ('Melanie', -2), ('Sarah Lee', -6),
                    ('J J', -14), ('Harry', -24), ('Nana Grace', -29)]
    sim = RecommenderEngine.similarities('Sung-Hoon', ratings)
    if sim == expected_sim:
        print("similarities works")
    else:
        print("similarities fails")

    expected_recs = [('Tandoor', 149.5), ('TheCommons', 128.0), ('DivinityCafe', 123.33333333333333), ('FarmStead', 69.5),
    ('TheSkillet', 66.0), ('LoopPizzaGrill', 62.0), ('IlForno', 33.0), ('McDonalds', -69.5),
    ('PandaExpress', -165.0)]
    recs = RecommenderEngine.recommendations('Sarah Lee', items, ratings, 3)

    recs_correct = True
    for i in range(len(expected_recs)):
        if recs[i][0] != expected_recs[i][0] or abs(recs[i][1] - expected_recs[i][1]) > 0.001:
            recs_correct = False
    if recs_correct:
        print("recommendations works")
    else:
        print("recommendations fails")


if __name__ == '__main__':
    driver()