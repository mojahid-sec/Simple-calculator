print('         <<< SIMPLE CALCULATOR >>>        ')
print(' <<< DEVELOPER MD. MOJAHIDUR RAHMAN [SAZED]>>>    ')
print('==================================================') 

def add_numbers():
    try:
        count=int(input('How many number do you want to add ?:    '))
    except ValueError:
        print('Invalid count! please enter only number  ')
        return 
    number_list=[]
    sum=0
    for i in range(1, count+1):
        while True:
            try:
                number=float(input(f'enter your number {i}: '))
                number_list.append(number)
                sum=sum+number
                break 
            except ValueError:
                print(' invalid input!!!!!!!! please enter valid number ')
    print('\n-----------------------------------------')
    input_str='+'.join(map(str, number_list))
    print(f'your added: {input_str}')
    print(f'the total sum is:{sum}')
    print('------------------------------------------\n')

def subtract_number():
    try:
        count=int(input('How many numbers do you want to subtract?:    '))
    except ValueError:
        print('sir , count value invalit ! ')
    if count<2:
        print('sir , you need at least 2 number to perform it. ')
        return 
    number_list=[]
    while True:
        try:
            first_number=float(input('enter your first number:    '))
            number_list.append(first_number)
            total_sub=first_number
            break
        except ValueError:
            print('sir , invalid input ')
    for make in range(2, count+1):
        while True:
            try:
                number=float(input(f'enter your number {make}:   '))
                number_list.append(number)
                total_sub=total_sub-number
                break
            except ValueError:
                print('sir , invalid input! please enter valid number . ')
    print('\n-----------------------------------------')
    input_str='-'.join(map(str, number_list))
    print(f'your subtract_number: {input_str}')
    print(f'the total subtract_number is:{total_sub}')
    print('------------------------------------------\n')
def multiply_number():
    try:
        count=int(input('How many numbers do you want to multiply?:   '))
    except ValueError:
        print('sir , input invalit ! ')
        return
    number_list=[]
    total_mul=1
    for mt in range(1, count+1):
        while True:
            try:
                number=float(input(f'sir input your number {mt}:    ')) 
                number_list.append(number)
                total_mul=total_mul*number 
                break
            except ValueError:
                print('sir , invalit input!')
    print('\n-----------------------------------------')
    input_str=' * '.join(map(str, number_list))
    print(f'your multiply_number: {input_str}')
    print(f'the total multiply_number is:{total_mul}')
    print('------------------------------------------\n')
def dev_number():
    try:
        count=int(input('How many numbers do you want to divide?:   '))
    except ValueError:
        print(' sir, invalid input!  ')
    if count<2:
        print('sir , you need at least 2 number to perform it. ')
        return
    number_list=[]
    while True:
        try:
            first_number=float(input(' enter your number first number:  '))
            number_list.append(first_number)
            total_dev=first_number
            break 
        except ValueError:
            print('sir invalid input!')
    for dv in range(2, count+1):
        while True:
            try:
                number=float(input(f'enter your number {dv}: '))
                if number==0:
                    print('sir ,zero not divide!')
                number_list.append(number)
                total_dev=total_dev/number
                break
            except ValueError:
                print('invalid input! ')
    print('\n-----------------------------------------')
    input_str=' / '.join(map(str, number_list))
    print(f'your divide number : {input_str}')
    print(f'the total divide number is:{total_dev}')
    print('------------------------------------------\n')
def average_number():
    try:
        count=int(input('How many numbers do you want to average: '))
    except ValueError:
        print('sir, input invalid !')
    if count==1:
        print('count 1 is not faund ')
        return   
    number_list=[]
    sum_a=0
    for i in range(1, count+1):
        while True:
            try:
                number=float(input('enter your number :   '))
                number_list.append(number)
                sum_a=sum_a+number
                average=sum_a/count
                break
            except ValueError:
                print('sir , input invalid !!!!!')
    print('\n-----------------------------------------')
    input_str='  '.join(map(str, number_list))
    print(f'your average count : {input_str}')
    print(f'the average number is:{average}')
    print('------------------------------------------\n')
while True:
    print('-----------------------------------')
    print('1. Addition (+)')
    print('2. Subtraction (-)')
    print('3. multiplication (*)')
    print('4. Devision (/)')
    print('5. average_number . ')
    print('6. Exit. ')
    print('------------------------------------')
    try:
        option=int(input(' Enter your option(1, 2, 3, 4, 5, 6):    '))
        if option==1:
            add_numbers()
        elif option==2:
            subtract_number()
        elif option==3:
            multiply_number()
        elif option==4:
            dev_number()
        elif option==5:
            average_number()
        elif option==6:
            print('Thank you for using the calculator,sir! ')
            break

        else:
            print('sir, option invalid ,option chois [ 1 to 6 ]')
    except ValueError:
        print('sir, invalid input')




    
    
    
    



                
                
                

        
