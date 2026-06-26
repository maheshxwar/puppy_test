def bark_times(n):
    for i in range(n):
        print("woof")

def wag_tail(times):
    for i in range(times):
        print("wag")
def bark():
    print("woof")
    print("woof")

def meow():
    print("meow")

# This part runs when you do: python animals.py
if __name__ == "__main__":
    print("Dog barks 3 times:")
    bark_times(3)
    print("Dog wags tail 2 times:")
    wag_tail(2)
    print("Dog barks 5 times:")
    bark_times(5)