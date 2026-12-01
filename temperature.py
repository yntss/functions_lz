def cel_to_far(cel = 0):
    return (cel*9/5)+32

def main():
    print('Эта программа переводит градусы Цельсия (°C) в градусы по Фаренгейту (°F)')
    cel=int(input('Введите температуру в градусах Цельсия (°C): '))
    print(f'{cel}°C градусов Цельсия в градусах по Фаренгейту: {cel_to_far(cel)}°F')

if __name__ == "__main__":
    main()