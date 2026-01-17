def get_advice(n, p, k, temp, rain, crop):
    advice = []
    if n < 50:
        advice.append("Increase Nitrogen fertilizer")
    if p < 30:
        advice.append("Increase Phosphorus fertilizer")
    if k < 20:
        advice.append("Increase Potassium fertilizer")
    if temp < 20:
        advice.append("Protect crops from cold")
    if rain < 100:
        advice.append("Consider irrigation")
    
    if not advice:
        advice.append("Conditions are good")
        
    return advice
