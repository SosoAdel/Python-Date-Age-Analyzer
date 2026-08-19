import datetime


people={}
order=[]
sunday_list = []
today = datetime.date(2021,1,1)

def valid(birth):
    birth_list = birth.split('-')
    if not birth_list[0].isdigit() or not birth_list[1].isdigit() or not birth_list[2].isdigit():
        return False
    if len(birth_list) != 3:
        return False
    day = int(birth_list[0])
    if day>31 or day<=0:
        return False
    month = int(birth_list[1])
    if month>12 or month<=0:
        return False
    year = int(birth_list[2])
    if year<=0 or year>today.year:
        return False
    if year==2021:
        if month>1:
            return False
        if day>1:
            return False
    return True

def compare(people):
    if len(people)==1:
        print('There is no oldest or youngest person')
        return

    for name, birth in people.items():
        oldest = name
        youngest = name
        List_first=birth.split('-')
        youngest_year=int(List_first[2])
        youngest_month=int(List_first[1])
        youngest_day=int(List_first[0])

        oldest_year=int(List_first[2])
        oldest_month=int(List_first[1])
        oldest_day=int(List_first[0])

        break
    for name, birth in people.items():
        birth_list = birth.split('-')
        day = int(birth_list[0])
        month = int(birth_list[1])
        year = int(birth_list[2])
        birth_date = datetime.date(year,month,day)
        age=today.year-birth_date.year
        if(today.month,today.day)<(birth_date.month,birth_date.day):
            age-=1
        order.append([age,name])
        day_name=birth_date.strftime('%A')
        if day_name.lower()=='sunday':
            sunday_list.append(name)
        print(name,' is ',age,' years old and she/he was born on ',day_name,'\n')




        if(year>youngest_year ):
             youngest_year=year
             youngest_month=month
             youngest_day=day
             youngest = name
        elif(year==youngest_year):
            if(month>youngest_month):
                youngest_month = month
                youngest_day = day
                youngest = name
            elif(month==youngest_month):
                if(day>youngest_day):
                    youngest_day = day
                    youngest = name

        if(year<oldest_year):
            oldest_year=year
            oldest_month=month
            oldest_day=day
            oldest = name
        elif(year==oldest_year):
            if(month<oldest_month):
                oldest_month=month
                oldest_day=day
                oldest = name
            elif(month==oldest_month):
                if(day<oldest_day):
                    oldest_day=day
                    oldest = name
    print(' The oldest one is ',oldest,'\n The youngest one is ',youngest,'\n Total people ',len(people))

def extra():
    order.sort(reverse=True)
    print(' The order of people from the largest to the smallest ',order)
    people_list=list(people.items())
    people_list.reverse()
    print(' input printing inversely ', people_list)
    print(' people born on sunday : ', sunday_list)



while True:
    name = input('enter your name or(done) for stop : ')
    if name.lower() == 'done':
        break
    while True:
        birth = input('enter your birth as dd-mm-yy : ')
        if(valid(birth)):
            people[name] = birth
            break
        else:
            print('invalid input for : ',name)

compare(people)
extra()

