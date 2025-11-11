# Slot Mania Casino
print('Welcome to ♣♠Slot Mania Casino♥♦')
import random
result=[]
credit=100
fee=5
print('Choose a slot Gamemode')
print('1: Tables')
print('2: Slot machines')
if input()=='1':
    print('Choose a table')
    print('1: Roulete')
    print('2: Lottery')
    if input()=='1':
        print('Welcome to my Roulete table!')
        print('You can bet on red or black or green')
        print(f'Credit: {credit}$')
        def roulette():
            global credit,number
            farba=number.upper()
            credit-=fee
        
            print(f'{credit}-{fee+fee}$')
            options = ('RED','GREEN','BLACK','BLACK','BLACK','BLACK','BLACK','BLACK','RED','RED','RED','RED','RED')
            option = random.choice(options)
            print(option)
            if farba==option=='GREEN':
                print('Jackpot')
                print(f'{credit}+50$')
                credit+=50
            elif farba==option:
                print('Win')
                print(f'{credit}+20$')
                credit+=20
            elif farba!=option:
                print(f'You bet on {number} you lose.')   
            if credit == 0:
                print('It seems you ran out of credit. :(') 
                print('Come back when you have more.')
                return
            result=[] 
            number = input()  
            roulette()
        number = input()
        roulette()    
    else:
        print('Welcome to LOTTERY!')
        print('You can bet a number between 1-32')
        def lottery():
            global credit,number,cislo
            credit-=fee
            credit-=fee
            print(f'{credit}-{fee+fee}$')
            options = ('1','2','3','4','5','6','7','8','9','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','31','32')
            option = random.choice(options)
            print(f'Lottery number is: {option}')
            if option==cislo:
                credit+=1000
                print(f'{credit}$ + 1000$')
                print('You won the lottery')
            if credit==0:
                print('It seems you ran out of credit. :(') 
                print('Come back when you have more.')    
            
        
            cislo=input()
            lottery()
        cislo=input()
        lottery()
else:
    print('Choose a slot machine')
    print('1: Lanes 3')
    print('2: lanes 5')
    if input()=='1':
        print('Welcome to my slot machine!')
        print(f'Credit: {credit}$')

        def casino():
            global result,credit
            input()
            credit-=fee
            print(f'{credit}-{fee}$')
            for i in range(1,4):
                options = ('♥','♦','♣','♠')
                option = random.choice(options)
                result.append(option)
            print(result)
        
            if result[0]== result[1] == result[2]:
                print('Jackpot')
                print(f'{credit}+50$')
                credit+=50
            if credit == 0:
                print('It seems you ran out of credit. :(') 
                print('Come back when you have more.')
                return
            result=[]   
            casino()
        casino()
    else:
        print('Welcome to my slot machine!')
        print(f'Credit: {credit}$')
        def slot_machine():
            global result,credit
            input()
            credit-=fee
            print(f'{credit}-{fee}$')
            for i in range(1,6):
                options = ('♥','♦','♣','♠')
                option = random.choice(options)
                result.append(option)
            print(result)
        
            if result[0]== result[1] == result[2]==result[3]==result[4]:
                print('Jackpot')
                print(f'{credit}+100$')
                credit+=100
            if credit == 0:
                print('It seems you ran out of credit. :(') 
                print('Come back when you have more.')
                return
            result=[]   
            slot_machine()
        slot_machine()        
            
