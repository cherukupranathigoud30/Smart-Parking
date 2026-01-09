from parking_manager import ParkingLot
from predictor import predict_availability
import time

def main():
    parking = ParkingLot(total_slots=10)

    print("🚗 Smart Parking Availability Finder Started\n")

    while True:
        parking.update_random_status()
        available = parking.get_available_slots()

        prediction = predict_availability(len(available))

        print("Available Slots:", available)
        print("AI Prediction:", prediction)
        print("-" * 40)

        time.sleep(5)

if __name__ == "__main__":
    main()
