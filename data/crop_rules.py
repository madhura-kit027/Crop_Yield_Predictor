def predict_yield(n, p, k, temp, rain, crop):
    
    base_yield = {
        "Wheat": 3000,
        "Rice": 4000,
        "Maize": 3500,
        "Sugarcane": 5000
    }
    
    yield_value = base_yield.get(crop, 3000)
    
   
    yield_value += (n-50)*10 + (p-30)*8 + (k-20)*5
    yield_value += (temp-25)*15 + (rain-100)*2
    
    return max(500, int(yield_value))
