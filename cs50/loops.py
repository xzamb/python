

def get_number():
    return int(input("number: "))

def meow():
      while True:
        number = get_number()
        if(number > 0):
            for _ in range(number):
                print("Meowwwww")
        else:
            break;



def print_matrix(number):
    for _ in range(number):
        for _ in range(number):
            print("X", end="")
        print("", end="\n")


def print_fruits():
    fruits = {'banana': 10, 'apple': 8, 'lemon': 5}
    for key in fruits:
        fruit_price = fruits[key]
        if(key != 'banana'):
            print(f'The price of the fruit {key} is: {fruit_price}')

def main():
    print_fruits()


main()