import random


class Cat:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.happiness = 70
        self.energy = 80
        self.day = 0

    def eat(self):
        self.hunger -= random.randint(15, 25)
        self.energy -= 5
        return f"{self.name} їсть"

    def play(self):
        self.happiness += random.randint(10, 20)
        self.hunger += random.randint(5, 15)
        self.energy -= random.randint(10, 20)
        return f"{self.name} грається"

    def sleep(self):
        self.energy += random.randint(20, 30)
        self.hunger += random.randint(10, 20)
        return f"{self.name} спить"

    def live_day(self):
        self.day += 1
        print(f"\nДень {self.day}: {self.name}")
        print(f"Голод: {self.hunger}, Щастя: {self.happiness}, Енергія: {self.energy}")

        if self.hunger > 70:
            print(self.eat())
        elif self.energy < 30:
            print(self.sleep())
        elif self.happiness < 50:
            print(self.play())
        else:
            action = random.choice([self.eat, self.play, self.sleep])
            print(action())

        self.hunger = max(0, min(100, self.hunger))
        self.happiness = max(0, min(100, self.happiness))
        self.energy = max(0, min(100, self.energy))

        if self.hunger >= 100 or self.happiness <= 0:
            print(f"{self.name} помер...")
            return False
        return True


cat = Cat("Мурчик")
for day in range(30):
    if not cat.live_day():
        break