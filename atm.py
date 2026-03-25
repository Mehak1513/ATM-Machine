from amount import amount

def atm():
    print('welcome to sbi atm')
    def card_insert():
        card_insert=input('insert your card')
        if card_insert=='card':
            pin_check()
           # 
        else:
            print('invalid card')
        
    def pin_check():
        print('1)check balance\n2)withdraw')
        user_selection=int(input('select the option'))
        if user_selection==1:
            check_balance()
        elif user_selection==2:
             withdraw()
        else:
            print('invalid selection')
    def check_balance():
        print('this is your amount:=>',amount)

    def withdraw():
        user_amount=int(input('enter your amount'))
        bacha_paisa=amount-user_amount
        print('this is your amount=>',bacha_paisa)
        g=open(r'amount.py','w')
        g.write(f'amount={bacha_paisa}')
        g.close()
        

    card_insert()  
atm()