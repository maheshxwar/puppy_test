def describe_dog(dog):
    return f"{dog['name']} is {dog['age']} years old and is {dog['color']}"

if __name__ == "__main__":
    rex = {"name": "Rex", "age": 5, "color": "brown"}
    buddy = {"name": "Buddy", "age": 2, "color": "white"}
    
    print(describe_dog(rex))
    print(describe_dog(buddy))
    
    # All dogs in a list of dictionaries
    all_dogs = [rex, buddy]
    all_dogs.append({"name": "Luna", "age": 1, "color": "black"})
    
    print("\nAll dogs:")
    for dog in all_dogs:
        print(describe_dog(dog))