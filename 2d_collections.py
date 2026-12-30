food = ["rice", "potato", "grain"]
cars = ["lambo","buggati","bmw"]
houses = ["bamboo","building","normal"]
objects = [food,cars,houses]
for collection in objects:
    for item in collection:
        print(item,end=" ")
    print()