import random


class Student:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.knowledge = 50
        self.mood = 50
        self.money = 100
        self.alive = True


    def study(self):
        print("📚 Студент навчається")
        self.knowledge += 10
        self.mood -= 5
        self.health -= 3
        self.money -= 5

    def work(self):
        print("💼 Студент працює")
        salary = random.randint(20, 50)
        self.money += salary
        self.health -= 5
        self.mood -= 3
        print(f"Зароблено: {salary}$")

    def rest(self):
        print("🎮 Студент відпочиває")
        self.mood += 10
        self.health += 5
        self.money -= 15

    def status(self):
        print(
            f"Здоров'я: {self.health} | "
            f"Знання: {self.knowledge} | "
            f"Настрій: {self.mood} | "
            f"Гроші: {self.money}"
        )


    def check_alive(self):
        if self.health <= 0:
            print(" Студент захворів і не зміг продовжити навчання")
            self.alive = False
        elif self.knowledge <= 0:
            print(" Студента відрахували")
            self.alive = False
        elif self.mood <= 0:
            print(" Студент вигорів морально")
            self.alive = False


    def choose_action(self):
        if self.money < 20:
            self.work()
        elif self.knowledge < 40:
            self.study()
        elif self.mood < 40:
            self.rest()
        else:
            random.choice([self.study, self.work, self.rest])()


    def live_day(self, day):
        print(f"\n📅 День {day}")
        self.choose_action()
        self.status()
        self.check_alive()



student = Student("Bogdan")

for day in range(1, 366):
    if not student.alive:
        break
    student.live_day(day)

print("\n🏁 Рік завершено!")
