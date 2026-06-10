import random
count=0
for number in range(10):
    player=int(input("Сделайте ход - 1-камень, 2-ножницы, 3-бумага: "))
    if player==1:
        print("Ваш ход Камень")
    elif player==2:
        print("Ваш ход Ножницы")
    elif player==3:
        print("Ваш ход Бумага")
    else:
        print("Я вас не понимаю")
    comp=random.randint(1,3)
    if comp==1:
        print("Ход компьютера Камень")
    elif comp==2:
        print("Ход компьютера Ножницы")
    elif comp==3:
        print("Ход компьютера Бумага")
    if player==1 and comp==2:
        print("Вы победили!!!")
        count+=1
    elif player==1 and comp==3:
        print("Вы проиграли")
    elif player==2 and comp==1:
        print("Вы проиграли!")
    elif player==2 and comp==3:
        print("Вы победили!!!")
        count+=1
    elif player==3 and comp==1:
        print("Вы победили!!!")
        count+=1
    elif player==3 and comp==2:
        print("ВЫ проиграли!")
    elif player==comp:
        print("Ничья!")
    print(f"Ваши победы {count}")
    if count==3:
        print("Вы победили!!!")
        break