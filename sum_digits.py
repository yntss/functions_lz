def sum_digits(a):
    sum=0
    while a>0:
        sum += a%10
        a//=10
    return(sum)

def main():
    print('Этот код вычисляем сумму всех цифр в числе')
    a=int(input('Введите число, сумму цифр которого хотите подсчитать: '))
    print(f'Сумма всех цифр в числе: {sum_digits(a)}')

if __name__ == "__main__":
    main()
