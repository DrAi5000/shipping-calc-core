BASE_FEE = 5.00
PER_KG_RATE = 1.20

def calculate_shipping(weight_kg: float, tier: str = "standard") -> float:
  if weight_kg <= 0:
    raise ValueError("Weight must be greater than zero")
  cost = BASE_FEE + (weight_kg * PER_KG_RATE)
  if tier == "express":
    cost = cost * 1.5
  return round(cost, 2)
