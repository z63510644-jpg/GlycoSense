from __future__ import annotations

def validate(data: dict) -> list[str]:
    errors = []
    ranges = {"age": (18, 110), "glucose": (40, 500), "bmi": (10, 80), "systolic": (60, 260)}
    for key, (lo, hi) in ranges.items():
        value = data.get(key)
        if value is None or not lo <= float(value) <= hi:
            errors.append(key)
    if data.get("activity") not in ("low", "adequate"):
        errors.append("activity")
    return errors

def assess(data: dict) -> dict:
    """Transparent educational scoring rules; not a validated clinical model."""
    if validate(data):
        raise ValueError("Invalid assessment inputs")
    contributions = {}
    g = float(data["glucose"])
    contributions["glucose"] = 25 if g >= 126 else 12 if g >= 100 else 0
    bmi = float(data["bmi"])
    contributions["bmi"] = 15 if bmi >= 30 else 7 if bmi >= 25 else 0
    bp = float(data["systolic"])
    contributions["systolic"] = 12 if bp >= 140 else 5 if bp >= 130 else 0
    contributions["family"] = 15 if data["family_history"] else 0
    contributions["activity"] = 8 if data["activity"] == "low" else 0
    contributions["smoking"] = 5 if data["smoking"] else 0
    contributions["age"] = 5 if int(data["age"]) >= 45 else 0
    score = min(100, sum(contributions.values()))
    band = "low" if score < 25 else "moderate" if score < 50 else "high"
    factors = [key for key, value in contributions.items() if value > 0]
    return {"score": score, "band": band, "contributions": contributions,
            "factors": factors, "data": dict(data)}
