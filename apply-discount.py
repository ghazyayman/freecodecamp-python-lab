def apply_discount(price, discount):
    # 1. Strict type checking (excludes Booleans)
    if type(price) not in [int, float]:
        return "The price should be a number"
    
    if type(discount) not in [int, float]:
        return "The discount should be a number"
    
    # 2. Check if price is positive
    if price <= 0:
        return "The price should be greater than 0"
    
    # 3. Check if discount is within the 0-100 range
    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"
    
    # 4. Calculate and return the final price
    # Logic: Final = Original - (Original * Percentage)
    final_price = price * (1 - discount / 100)
    return final_price