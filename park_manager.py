class User:
    def __init__(self, name, phone, seria, age):
        self.username = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.password = "0000"
        self.is_active = True
        self.is_admin = False

    def edit(self):
        field = input(' 1:username\n 2:phone \n 3:age: \n 4:password :')
        new_field = input('new : ')

        if field == '1':
            self.username = new_field
        elif field == '2':
            self.phone = new_field
        elif field == '3':
            self.age = new_field
        elif field == '4':
            self.password = new_field
        else:
            print("Noto'g'ri tanlov")

u1 = User('user',12345,12345,54)

class Car:
    def __init__(self, model, brand, year, seria):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True

class Order:
    def __init__(self, user_id, car_id, date_start, date_end):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True

class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []

    def public_cars(self):
        count = 0
        for item in self.cars:
            if item.is_active:
                count += 1
                print(f'{count}. model: {item.model} brand:{item.brand}')

        if count == 0:
            print("Hozircha bo'sh mashina yo'q")

    def add_user(self):
        name =input('username:')
        phone =input('phone:')
        seria =input('seria:')
        age =input('age:')
        u = User(name,phone,seria,age)
        self.users.append(u)

    def view_users(self):
        count = 0
        for item in self.users:
            count+=1
            print(f"{count}. username: {item.username} phone:{item.phone} seria:{item.seria}")

    def add_car(self):
        model = input('model:')
        brand = input('brand:')
        year = input('year:')
        seria = input('seria:')
        c = Car(model, brand, year, seria)
        self.cars.append(c)

    def view_cars(self):
        count = 0
        for item in self.cars:
            count += 1
            print(f"{count}. model: {item.model} brand:{item.brand} year:{item.year} seria:{item.seria}")

    def login(self):
        enter_count = 0

        while enter_count < 3:
            name = input("username: ")
            password = input("password: ")

            for item in self.users:
                if item.username == name and item.password == password:
                    return item, True

            enter_count += 1
            print("Login yoki parol hato qayta urinib ko'ring")

        print("Kirish bloklandi")
        return  None, False

    def create_oder(self, user: User):
        print("\n --- Mashina bron qilish ---")

        free_cars = []
        for car in self.cars:
            if car.is_active:
                free_cars.append(car)

        if len(free_cars) == 0:
            print("Hozircha bo'sh mashina yo'q")
            return

        print("\n --- Bo'sh mashinalar ro'yhati ---")
        index = 1
        for car in free_cars:
            print(f"{index}. {car.model} | {car.brand} | {car.year}")
            index += 1

        try:
            tanlov = int(input("Mashina raqamini tanlang: "))
        except ValueError:
            print("Raqam kiriting!")
            return

        tanlov_index = tanlov - 1
        if tanlov_index < 0 or tanlov_index >= len(free_cars):
            print("Bunday raqamdagi mashina yo‘q!")
            return

        car = free_cars[tanlov_index]

        date_start = input("Bron boshlanish kuni: ")
        date_end = input("Bron tugash kuni: ")

        order = Order(user, car, date_start, date_end)

        self.orders.append(order)

        car.is_active = False

        print(f"\n {car.model} muvaffaqiyatli band qilindi!")

    def view_orders(self):
        if len(self.orders) == 0:
            print("Hozircha hech qanday order yo‘q")
            return

        print("\n--- Barcha buyurtmalar ---")
        i = 1
        for order in self.orders:
            print(f"{i}. User: {order.user_id.username} | Car: {order.car_id.model} | "
                  f"Start: {order.date_start} | End: {order.date_end}")
            i += 1

park = Park('park1')
admin = User('admin', 123456, 1234, 12)
admin.is_admin = True
park.users.append(admin)
park.users.append(u1)

def taxi_manager(p:Park,u:User):
    while True:
        kod = input(" 1.edit \n 2. public cars \n 3. book car\n break :")
        if kod=='1':
            u.edit()
        elif kod=='2':
            p.public_cars()
        elif kod=='3':
            p.create_oder(u)
        else:
            break

def admin_manager(p:Park,u:User):
    while True:
        kod = input(" 1. add user\n 2. add car \n 3. view users \n 4. views cars \n 5.view order \n 6. book order \n break : ")
        if kod=='1':
            p.add_user()
        elif kod=='2':
            p.add_car()
        elif kod=='3':
            p.view_users()
        elif kod=='4':
            p.view_cars()
        elif kod=='5':
            p.view_orders()
        elif kod=='6':
            p.create_oder(u)
        else:
            break

def park_manager(p: Park):
    item = p.login()
    if item[1]:
        if item[0].is_admin:
            admin_manager(p,item[0])
        else:
            taxi_manager(p,item[0])
    else:
        print("xato")

park_manager(park)
