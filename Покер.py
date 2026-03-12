from random import sample, shuffle
# ФУНКЦИЯ ДЛЯ СОРТИРОВКИ КАРД ПО ВОЗРАСТАНИЮ НОМИНАЛА (ДЛЯ КАРТ, УЖЕ ИЗБАВЛЕННЫХ ОТ МАСТИ)
def sort_digs(digit):
    slovar_card_val = {'2': 1, '3': 2, '4': 3, '5': 4, '6': 5, '7': 6, '8': 7, '9': 8, '10': 9, 'J': 10, 'Q': 11, 'K': 12, 'A': 13}
    return slovar_card_val[digit]
# ФУНКЦИЯ ДЛЯ СОРТИРОВКИ КАРТ ПОСЛЕ РАЗДАЧИ (ПО ВОЗРАСТАНИЮ ЦИФР)
def sort_cards(card):
    slovar_card_val = {'2': 1, '3': 2, '4': 3, '5': 4, '6': 5, '7': 6, '8': 7, '9': 8, '10': 9, 'J': 10, 'Q': 11, 'K': 12, 'A': 13}
    return slovar_card_val[card[:-1]]    # возвращает порядковый номер карты из словаря 
# ФУНКЦИЯ ДЛЯ СОРТИРОВКИ КАРТ ПОСЛЕ РАЗДАЧИ (ПО МАСТИ)
def sort_masts(card):
    slovar_card_val = {'♠': 1, '♣': 2, '♦': 3, '♥': 4}
    return slovar_card_val[card[-1]]
# ПОПРОБУЕМ ОБЪЕДИНИТЬ 2 ПРЕДЫДУЩИХ ФУНКЦИИ ДЛЯ СОРТИРОВКИ СНАЧАЛА ПО НОМИНАЛУ, ПОТОМ ПО МАСТИ
def sort_cards_masts(card):
    slovar_dig_val = {'2': 1, '3': 2, '4': 3, '5': 4, '6': 5, '7': 6, '8': 7, '9': 8, '10': 9, 'J': 10, 'Q': 11, 'K': 12, 'A': 13}
    slovar_mast_val = {'♠': 1, '♣': 2, '♦': 3, '♥': 4}
    return (slovar_dig_val[card[:-1]], slovar_mast_val[card[-1]])
# ОБРАТНАЯ ФУНКЦИЯ - СОРТИРУЕМ КОЛОДУ СНАЧАЛА ПО МАСТИ, ПОТОМ ПО НОМИНАЛУ
def sort_masts_cards(card):
    slovar_dig_val = {'2': 1, '3': 2, '4': 3, '5': 4, '6': 5, '7': 6, '8': 7, '9': 8, '10': 9, 'J': 10, 'Q': 11, 'K': 12, 'A': 13}
    slovar_mast_val = {'♠': 1, '♣': 2, '♦': 3, '♥': 4}
    return (slovar_mast_val[card[-1]], slovar_dig_val[card[:-1]])

slovar_dig_val = {'2': 1, '3': 2, '4': 3, '5': 4, '6': 5, '7': 6, '8': 7, '9': 8, '10': 9, 'J': 10, 'Q': 11, 'K': 12, 'A': 13}
slovar_mast_val = {'♠': 1, '♣': 2, '♦': 3, '♥': 4}

# ГЕНЕРАЦИЯ КОЛОДЫ
masts = ['♠', '♣', '♥', '♦']
cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
coloda = []
for mast in masts:
    for card in cards:
        coloda.append(card+mast)

# ФУНКЦИЯ ДЛЯ ПЕРЕМЕШИВАНИЯ И РАЗДАЧИ КАРТ 
def shuffling(coloda):
    shuffle(coloda)     # перемешиваем колоду
    rasdacha = sample(coloda, 7)      # выбираем 7 рандомных карт (2 для игрока, 5 на столе)
    return rasdacha

# ФУНКЦИЯ ЗАПРОСА ПОВТОРНОЙ ИГРЫ    
def is_playing_again(answer='д'):
    print('Хотите сыграть? (Д=Да / Н=Нет)')
    answer = input()
    if answer.lower() == 'д':
        return True
    else:
        print('Приходите играть снова')
        return False

# ФУНКЦИИ ОПРЕДЕЛЕНИЯ КОМБИНАЦИИ
#1 ОПРЕДЕЛЕНИЕ НАЛИЧИЯ ПАРЫ, ДВУХ ПАР, СЕТА, ФУЛХАУЗА, КАРЕ
def pares(rasdacha):
    slovar_comb = {}
    sor_card = sorted(rasdacha, key=sort_cards)         # сортируем по возрастанию цифр
    rasdacha_dig = [i[:-1] for i in sor_card]           # оставляем только номинал
    slov_rasdachi = dict(zip([i[:-1] for i in rasdacha], [rasdacha_dig.count(i[:-1]) for i in rasdacha]))    # формируем словарь из встречавшихся номиналов карт и их количества в раздаче
    keys_sorted = sorted(slov_rasdachi, reverse=True, key=sort_digs)     # сортируем от старшей к младшей
    slov_rasdachi_sorted = {k: slov_rasdachi[k] for k in keys_sorted}
    #print(list(slov_rasdachi_sorted.items()))
    kolvo_par = (list(slov_rasdachi_sorted.values()).count(2), [k for k in slov_rasdachi_sorted if slov_rasdachi_sorted[k]==2]) # подсчитываем количество пар, а также карты, их образующие
    for k, v in list(slov_rasdachi_sorted.items()):                           # находим возможные комбинации
        if v==4:
            slovar_comb[8]=f'каре на {k}'   # кладем встречающиеся комбинации в словарь, где ключ - старшинство комбинации
            break
        if v==3:
            if kolvo_par[0]>0:
                slovar_comb[7]=f'фулхауз на {k} и {kolvo_par[-1][0]}'
            else:
                slovar_comb[4]=f'сет из {k}'
    if kolvo_par[0]==2:
        slovar_comb[3]=f"две пары: " + ' и '.join(kolvo_par[-1])
    elif kolvo_par[0]>2:
        slovar_comb[3]=f"две пары: " + ' и '.join(kolvo_par[-1][:-1])
    elif kolvo_par[0]==1:
        slovar_comb[2]=f"пара " + ' '.join(kolvo_par[-1]) 
    else:
        slovar_comb[1]=f'старшая карта {sor_card[-1]}'
    #print(list(slovar_comb.keys())[-1])                                    # выводим наивысшую комбинацию из встречавшихся
#2 ОПРЕДЕЛЕНИЕ НАЛИЧИЯ СТРИТА, ФЛЭША, СТРИТ-ФЛЭША, ФЛЭШ-РОЯЛЯ
    sor_mast_dig = sorted(rasdacha, key=sort_masts_cards)   # сортирует карты сначала по мастям, потом по номиналу
    slovar_mastey = {k: [card[-1] for card in rasdacha].count(k) for k in masts}    # считаем количество каждой масти в раздаче
    #print(slovar_mastey)
    sor_card = sorted(rasdacha, key=sort_cards)   # сортирует карты по возрастанию, независимо от масти
    #print(sor_card)
    set_rasdachi_1val = [i[:-1] for i in sor_card]
    sor_mast_dig = sorted(rasdacha, key=sort_masts_cards)
    #print(sor_mast_dig)
    counter, max_counter = 1, 1
    #if max(slovar_mastey.values())>=5:
     #   slovar_comb[6]='флэш'
    for k, v in list(slovar_mastey.items()):
        if v>=5:
            card_max_flash = [card for card in sor_card if card[-1]==k][-1]  # сохраняем наивысшую карты во флэше
            card_min_flash = [card for card in sor_card if card[-1]==k][-5]  # сохраняем минимальную карты для проверки на стрит-флэш
            slovar_comb[6]=f'флэш со старшей картой {card_max_flash}'
    for i in range(1, len(set_rasdachi_1val)):          # считаем количество идущих подряд номналов в отсортированном списке
        if slovar_dig_val[set_rasdachi_1val[i-1]]+1==slovar_dig_val[set_rasdachi_1val[i]]:
            counter += 1
            if counter>max_counter:
                max_counter=counter
                dig_max_strit = set_rasdachi_1val[i]       # всегда добавляем последнюю карту как наивысшую для стрита
        elif slovar_dig_val[set_rasdachi_1val[i-1]]==slovar_dig_val[set_rasdachi_1val[i]]:
            continue
        else:
            counter = 1
        #print(max_counter)
    if max_counter>=5:
        slovar_comb[5]=f'стрит до {dig_max_strit}'
      #  print(dig_max_strit)
        idx_max_strit = slovar_dig_val[dig_max_strit]
        dig_min_strit = [k for k, v in list(slovar_dig_val.items()) if v==(idx_max_strit-4)][0]  # находим наименьшую карту из стрита для дальнейших проверок (на флэш-рояль)
        #print(dig_min_strit)
    if slovar_comb.get(5, False) and slovar_comb.get(6, False) and dig_max_strit==card_max_flash[:-1] and dig_min_strit==card_min_flash[:-1]:
       # print(card_max_flash[:-1], card_min_flash[:-1])
        if card_max_flash[:-1]=='A':
            slovar_comb[10]=f'флэш_рояль до {card_max_flash}'
        else:
            slovar_comb[9]=f'стрит_флэш до {card_max_flash}'
    #print(slovar_comb[max(slovar_comb)])   # выводим наивысшую из встречавшихся комбинаций
    return (max(slovar_comb), slovar_comb[max(slovar_comb)])

win_comb_coeff = {1: -1, 2: -1, 3: 1, 4:2, 5:5, 6: 7, 7:12, 8:50, 9:100, 10:1000}
# СТАВКА И БАЛАНС
def stavka(rasdacha, balance=1000):
    if balance==0:
        print('Сожалеем, но на вашем балансе нет средств. Возвращайтесь в следующий раз')
    else:
        print(f'Введите вашу ставку (целое число), ваш текущий баланс: {balance}')
        while True:
            try:
                stav = input()
                stav = int(stav)  # Может вызвать ValueError
                break  # Если всё прошло, выходим из цикла
            except ValueError:
                print("Ошибка: введите корректное число!")
        while stav>balance:
            print(f'На вашем балансе не хватает средств, введите ставку в пределах {balance}')
            stav = int(input())
        idx = pares(rasdacha)[0]
        balance += win_comb_coeff[idx]*stav
        if idx<=2:
            print(f'К сожалению, вы проиграли. Ваш баланс: {balance}. Возможно, повезёт в следующий раз')
        #elif idx==3:
        #    print(f'Ничья! Ваш баланс остаётся прежним: {balance}')
        elif idx>=8:
            print(f'ВЫ СОРВАЛИ ДЖЕК-ПОТ! Ваш выигрыш: {win_comb_coeff[idx]*stav}, ваш текущий баланс: {balance}!')
        else:
            print(f'Поздравляем! Вы выиграли {win_comb_coeff[idx]*stav}, ваш текущий баланс: {balance}. Сыграйте еще!')
        return balance

balance = 1000
# определение комбинации при раздаче на одного и всех открытых картах на столе 
while is_playing_again(answer='Д') and balance!=0:
    rasdacha = shuffling(coloda)
    balance = stavka(rasdacha, balance)
    #rasdacha = ['Q♥', '5♥', '8♣', '5♦', '3♦', 'Q♣', '3♥']
    print('Ваши карты: ' + ' '.join(rasdacha[:2]))      
    print('Карты на столе: ' + ' '.join(rasdacha[2:]))
    print('Ваша комбинация: ' + ''. join(pares(rasdacha)[-1]), end='\n\n')
    # ВСПОМОГАТЕЛЬНАЯ СОРТИРОВКА РАЗДАЧИ ДЛЯ ОПРЕДЕЛЕНИЯ КОМБИНАЦИИ 
    sor_card = sorted(rasdacha, key=sort_cards)   # сортирует карты по возрастанию, независимо от масти
    #print(*sor_card)
    sor_mast = sorted(rasdacha, key=sort_masts)     # сортирует карты по мастям, независимо от номинала
    #print(*sor_mast)
    sor_dig_mast = sorted(rasdacha, key=sort_cards_masts)   # сортирует карты сначала по возрастанию номинала, при совпадении - по масти
    #print(*sor_dig_mast)
    sor_mast_dig = sorted(rasdacha, key=sort_masts_cards)   # сортирует карты сначала по мастям, потом по номиналу
    #print(*sor_mast_dig)
    #pares(rasdacha)
# ОПРЕДЕЛЕНИЕ ВЕРОЯТНОСТИ ВЫПАДЕНИЯ КОМБИНАЦИЙ С ТОЧНОСТЬЮ ДО ТЫСЯЧНЫХ
#slovar_ver_comb = {}
#for i in range (1000000):
 #   rasdacha = shuffling(coloda)
  #  idx = pares(rasdacha)
   # slovar_ver_comb[idx] = slovar_ver_comb.setdefault(idx, 0) + 1
#for k, v in slovar_ver_comb.items():
 #   slovar_ver_comb[k]=v/1000000
#print(slovar_ver_comb)
print('Ваш баланс на момент окончания игры: ' + str(balance) or '0')


