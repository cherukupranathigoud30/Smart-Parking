def predict_availability(available_count):
    if available_count == 0:
        return "❌ Parking Full – Try another location"
    elif available_count <= 3:
        return "⚠️ Limited slots available"
    else:
        return "✅ Parking slots available"
