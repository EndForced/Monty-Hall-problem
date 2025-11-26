import random

def prove(iterations, open_players_choice = False ):
    # for res
    res = {"random_success":0, "smart_success":0}
    #for informative stats
    for i in range(iterations):
        #door picked by player
        picked_up_index = random.randint(0,2)

        #selecting prize door
        a = [0,0,0]
        a[random.randint(0,2)] = 1

        #removing one door
        empty:int
        for j in range(3):
            if a[j] == 0 and (open_players_choice or j != picked_up_index):
                empty = j
                break


        #excluding it from our choices
        cool_indexes = [0,1,2]
        cool_indexes.remove(empty)

        #random strategy
        if a[cool_indexes[random.randint(0,1)]]: res["random_success"] += 1


        if picked_up_index in cool_indexes:
            cool_indexes.remove(picked_up_index)
            if a[cool_indexes[0]]:
                res["smart_success"] +=1

        else: res["smart_success"] += a[cool_indexes[random.randint(0,1)]]


    print(f"Results after {iterations} iterations with {'doors chosen by player could be open' if open_players_choice else r'doors chosen by player could not be open'}: \n"
          f"Success rate using random picking:        {res['random_success']/iterations},\n"
          f"Success rate using swapping strategy      {res['smart_success']/iterations}")






prove(iterations= 10_000, open_players_choice=False)

