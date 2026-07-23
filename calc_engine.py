import numpy as np

# Material properties dictionary (Yield Strength in MPa)
MATERIAL_PROPERTIES = {
    "Plywood": {"yield_strength": 30.0, "density": 600, "description": "Lightweight, easy to work with, moderate load capacity."},
    "Solid Oak Wood": {"yield_strength": 55.0, "density": 750, "description": "Strong, aesthetic, durable for high loads."},
    "Aluminum 6061": {"yield_strength": 240.0, "density": 2700, "description": "High strength-to-weight ratio, ideal for portable designs."},
    "Mild Steel": {"yield_strength": 250.0, "density": 7850, "description": "Extremely strong, heavy, maximum load durability."}
}

def analyze_desk_structure(length_cm, width_cm, thickness_cm, load_kg, material_name):
    """
    Performs mechanical engineering stress, load distribution,
    and factor of safety (FoS) calculations for the foldable desk.
    """
    # Convert inputs to standard SI units (Meters & Newtons)
    L = length_cm / 100.0        # Length in meters
    W = width_cm / 100.0         # Width in meters
    t = thickness_cm / 100.0     # Thickness in meters
    P = load_kg * 9.81           # Load/Force in Newtons (F = m * g)

    # 1. Calculate Maximum Bending Moment (M) for center point load
    bending_moment = (P * L) / 4.0   # Newton-meters (N·m)

    # 2. Moment of Inertia (I) for rectangular tabletop cross-section: I = (W * t^3) / 12
    I = (W * (t**3)) / 12.0          # m^4

    # 3. Distance from neutral axis to extreme outer surface fiber (y)
    y = t / 2.0                      # meters

    # 4. Flexural Stress (Sigma) = (M * y) / I
    if I > 0:
        stress_pa = (bending_moment * y) / I
        stress_mpa = stress_pa / 1e6  # Convert Pascals to MegaPascals (MPa)
    else:
        stress_mpa = 0.0

    # 5. Retrieve Material Strength & Calculate Factor of Safety (FoS)
    material_info = MATERIAL_PROPERTIES.get(material_name, MATERIAL_PROPERTIES["Plywood"])
    yield_strength_mpa = material_info["yield_strength"]

    if stress_mpa > 0:
        factor_of_safety = yield_strength_mpa / stress_mpa
    else:
        factor_of_safety = 99.0

    # 6. Safety Evaluation
    is_safe = factor_of_safety >= 2.0
    status_msg = "SAFE (Structurally Sound)" if is_safe else "UNSAFE (Risk of Permanent Deformation)"

    return {
        "bending_moment_nm": round(bending_moment, 2),
        "stress_mpa": round(stress_mpa, 2),
        "factor_of_safety": round(factor_of_safety, 2),
        "is_safe": is_safe,
        "status_msg": status_msg,
        "material_desc": material_info["description"]
    }