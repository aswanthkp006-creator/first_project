time_slots=[['12am-1am',0,0,0],['1am-2am',0,0,0],['2am-3am',0,0,0],['3am-4am',0,0,0],['5am-6am',0,0,0],['7am-8am',0,0,0],['8am-9am',0,0,0],['9am-10am',0,0,0],['10am-11am',0,0,0],['11am-12pm',0,0,0],['12pm-1pm',0,0,0],['1pm-2pm',0,0,0],['2pm-3pm',0,0,0],['3pm-4pm',0,0,0],['4pm-5pm',0,0,0],['5pm-6pm',0,0,0],['6pm-7pm',0,0,0],['8pm-9pm',0,0,0],['9pm-10pm',0,0,0],['10pm-11pm',0,0,0],['11pm-12am',0,0,0],]
turf=["5's football","7's football","11's football"]
price=[1000,1300,2000]
bookings=[]
selected_turf=''
def book_turf():
    name=input('Enter your name :')
    phoneNo=int(input('Enter your phone no :'))
    email=input('Enter your email :')
    player_count=int(input('set player count :'))
    if player_count<=10:
        turf_type=1
    elif player_count<=14:
        turf_type=2
    else:
        turf_type=3
    selected_turf=turf[turf_type-1]
    print(selected_turf)
    index=0
    for i in time_slots:
        if i[turf_type]==0:
            status='avaliable'
        else:
            status='booked'
        print(index,' ',i[0],' : ',status)
        index+=1
    chosed_slot=int(input('chose a time slot :'))
    time_slots[chosed_slot][turf_type]=1
    cost=price[turf_type-1]
    bookings.append(['Name :'+name,'Phone No :'+str(phoneNo),'Email :'+email,'Player count'+str(player_count),'Turf type :'+str(selected_turf),'Total cost :'+str(cost)])
    print('*'*20)
    for i in bookings[-1]:
        print(i)
    print('*'*20)
    
    
def today_bookings():
    for i in bookings:
        print('*'*20)
        for j in i:
            print(j)
        print('*'*20)

while True:
    print('1 book turf')
    print('2 view bookings')
    print('3 quit')
    choice=int(input('Enter your choice :'))
    if choice == 1:
       book_turf()
    elif choice == 2:
        today_bookings()
    elif choice ==3:
        break
    else:
        print('invalid input')


