from data.crop_rules import predict_yield
from services.advisory import get_advice

def get_prediction(data):
    n = int(data["n"])
    p = int(data["p"])
    k = int(data["k"])
    temp = float(data["temp"])
    rain = float(data["rain"])
    crop = data["crop"]
    
    predicted_yield = predict_yield(n, p, k, temp, rain, crop)
    advice = get_advice(n, p, k, temp, rain, crop)
    
    return predicted_yield, advice
