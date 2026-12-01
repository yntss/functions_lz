def is_even(a):
    if a%2==0:
        return(f'Число {a} - чётное')
    else:
        return(f'Число {a} - нечётное')

def main():
    print('Этот код проверяет число на чётность')
    a=int(input('Введите число, которое хотите проверить: '))
    print(is_even(a))

if __name__ == "__main__":
    main()