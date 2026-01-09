import random

class ParkingLot:
    def __init__(self, total_slots):
        self.total_slots = total_slots
        self.slots = {i: "Available" for i in range(1, total_slots + 1)}

    def update_random_status(self):
        slot = random.randint(1, self.total_slots)
        self.slots[slot] = random.choice(["Available", "Occupied"])

    def get_available_slots(self):
        return [slot for slot, status in self.slots.items() if status == "Available"]
