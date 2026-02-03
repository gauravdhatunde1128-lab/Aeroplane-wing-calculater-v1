# ---------------------------------------
# AIRCRAFT WING FORMULA CALCULATOR
# ---------------------------------------

import math

print("✈️ Aircraft Wing Formula Calculator ✈️\n")

# -----------------------------
# INPUT SECTION
# -----------------------------
rho = float(input("Enter air density ρ (kg/m^3): "))
V = float(input("Enter aircraft velocity V (m/s): "))
S = float(input("Enter wing area S (m^2): "))
W = float(input("Enter aircraft weight W (N): "))
CL = float(input("Enter coefficient of lift CL: "))
CD = float(input("Enter coefficient of drag CD: "))
b = float(input("Enter wing span b (m): "))

# For MAC calculation
c_root = float(input("Enter root chord length (m): "))
c_tip = float(input("Enter tip chord length (m): "))

# -----------------------------
# CALCULATIONS
# -----------------------------

# 1. Lift Force
Lift = 0.5 * rho * V**2 * S * CL

# 2. Drag Force
Drag = 0.5 * rho * V**2 * S * CD

# 3. Wing Loading
Wing_Loading = W / S

# 4. Aspect Ratio
Aspect_Ratio = b**2 / S

# 5. Lift Coefficient (recalculated)
CL_calculated = Lift / (0.5 * rho * V**2 * S)

# 6. Stall Speed
V_stall = math.sqrt((2 * W) / (rho * S * CL))

# 7. Mean Aerodynamic Chord (MAC)
lambda_ratio = c_tip / c_root
MAC = (2/3) * c_root * ((1 + lambda_ratio + lambda_ratio**2) / (1 + lambda_ratio))

# -----------------------------
# OUTPUT SECTION
# -----------------------------
print("\n📊 RESULTS 📊")
print("-----------------------------------")
print(f"Lift Force (L)           : {Lift:.2f} N")
print(f"Drag Force (D)           : {Drag:.2f} N")
print(f"Wing Loading (W/S)       : {Wing_Loading:.2f} N/m^2")
print(f"Aspect Ratio (AR)        : {Aspect_Ratio:.2f}")
print(f"Lift Coefficient (CL)    : {CL_calculated:.3f}")
print(f"Stall Speed (V_stall)    : {V_stall:.2f} m/s")
print(f"Mean Aerodynamic Chord   : {MAC:.2f} m")
print("-----------------------------------")
print("✅ Calculation Completed Successfully")
