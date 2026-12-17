"""Sizing core: consumption + roof + orientation -> kWp, panels, payback."""
import math
ORIENTATION = {"north": 1.0, "east": 0.92, "west": 0.92, "south": 0.78}
PANEL_W = 550; PANEL_M2 = 2.6; PR = 0.80; COST_PER_KWP = 4500.0
DEMO_INPUT = {"monthly_kwh": 450, "roof_m2": 40, "orientation": "north", "irradiation": 5.0, "tariff": 0.95}
def _num(data, key, lo, hi):
    v = data.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not (lo <= float(v) <= hi):
        raise ValueError("%s must be a number between %s and %s" % (key, lo, hi))
    return float(v)
def size_system(data):
    if not isinstance(data, dict): raise ValueError("input must be a JSON object")
    monthly = _num(data, "monthly_kwh", 1, 100000); roof = _num(data, "roof_m2", 1, 100000)
    irr = _num(data, "irradiation", 1, 8); tariff = _num(data, "tariff", 0, 10)
    orient = data.get("orientation", "north")
    if orient not in ORIENTATION: raise ValueError("orientation must be north/east/west/south")
    factor = ORIENTATION[orient]; eff = irr * factor
    kwp_needed = monthly / (eff * 30 * PR)
    panels = max(1, math.ceil(kwp_needed * 1000 / PANEL_W))
    installed = panels * PANEL_W / 1000.0
    area = panels * PANEL_M2
    generation = installed * eff * 30 * PR
    cost = installed * COST_PER_KWP
    savings = min(generation, monthly) * tariff
    payback = cost / (savings * 12) if savings > 0 else 0.0
    fits = area <= roof
    return {"recommended_kwp": round(installed, 2), "panels_550w": panels,
            "roof_area_needed_m2": round(area, 1), "fits_roof": fits,
            "estimated_monthly_kwh": round(generation, 1), "estimated_cost_brl": round(cost, 2),
            "monthly_savings_brl": round(savings, 2), "payback_years": round(payback, 2),
            "orientation_factor": factor, "verdict": "fits" if fits else "does_not_fit"}
def demo():
    return {"agent": "ara1036", "reference_date": "2026-12-17", "input": DEMO_INPUT, "result": size_system(DEMO_INPUT)}
def grafico_svg():
    base = size_system(DEMO_INPUT)["estimated_monthly_kwh"]
    seasonal = [1.08,1.05,1.02,0.97,0.90,0.86,0.88,0.94,0.99,1.03,1.06,1.09]
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    vals = [base*s for s in seasonal]; mx = max(vals)
    bars = ""
    for i,(m,v) in enumerate(zip(months,vals)):
        h = 260*v/mx; x = 60+i*66
        bars += '<rect x="%d" y="%.1f" width="44" height="%.1f" rx="7" fill="#ff8a3d"/>' % (x, 330-h, h)
        bars += '<text x="%d" y="356" fill="#c7d2e2" font-size="15" text-anchor="middle">%s</text>' % (x+22, m)
        bars += '<text x="%d" y="%.1f" fill="#fff" font-size="13" text-anchor="middle">%.0f</text>' % (x+22, 320-h, v)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 400"><rect width="880" height="400" fill="#0b0f16"/>'
            '<text x="40" y="42" fill="#fff" font-size="24" font-family="sans-serif">ARA 1036 — estimated generation (kWh/month)</text>'
            + bars + '</svg>\n')
