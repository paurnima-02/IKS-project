from typing import Dict, List, Tuple

METHOD_INFO = {
    "Johad": {
        "region": "North and western dry/semi-arid India",
        "description": "A small earthen water-harvesting structure that captures surface runoff and supports groundwater recharge.",
        "benefits": ["Runoff harvesting", "Groundwater recharge", "Community-scale storage"],
    },
    "Khadin": {
        "region": "Rajasthan and other arid/semi-arid areas",
        "description": "A traditional runoff-farming system that retains monsoon runoff on agricultural land and improves soil moisture.",
        "benefits": ["Soil-moisture conservation", "Runoff capture", "Supports dryland agriculture"],
    },
    "Kund": {
        "region": "Arid and semi-arid western India",
        "description": "A traditional rainwater collection and storage structure suited to areas with limited reliable surface water.",
        "benefits": ["Rainwater harvesting", "Local storage", "Useful in water-scarce areas"],
    },
    "Stepwell": {
        "region": "Western and central India",
        "description": "A stepped access structure to a stored groundwater or water body, historically combining utility with architecture.",
        "benefits": ["Water access", "Long-term storage", "Cultural heritage value"],
    },
    "Baoli": {
        "region": "North and western India",
        "description": "A traditional stepped well/water-access structure used for storing and accessing groundwater.",
        "benefits": ["Groundwater access", "Water storage", "Heritage conservation"],
    },
    "Ahar-Pyne": {
        "region": "Bihar and eastern India",
        "description": "A traditional channel-and-reservoir irrigation network designed to capture and distribute seasonal water.",
        "benefits": ["Irrigation", "Seasonal flood/runoff management", "Agricultural support"],
    },
    "Bamboo Drip": {
        "region": "Northeastern India",
        "description": "A traditional low-cost irrigation technique using bamboo channels to deliver small quantities of water to crops.",
        "benefits": ["Efficient irrigation", "Low-cost materials", "Low-energy operation"],
    },
    "Surangam": {
        "region": "Kerala and parts of the Western Ghats",
        "description": "A traditional horizontal tunnel used to access groundwater in hilly/lateritic terrain.",
        "benefits": ["Groundwater access", "Suitable for hilly terrain", "Traditional low-energy technology"],
    },
}

def _score(method: str, row: Dict) -> float:
    rainfall = float(row["Annual_Rainfall_mm"])
    soil = str(row["Soil_Type"]).lower()
    terrain = str(row["Terrain"]).lower()
    scarcity = str(row["Water_Scarcity_Level"]).lower()
    water_table = float(row["Water_Table_Depth_m"])
    agri = float(row["Agricultural_Land_Percent"])
    state = str(row["State"]).lower()

    score = 0.0

    if method == "Khadin":
        if rainfall < 900: score += 4
        if terrain in {"plain", "plateau"}: score += 2
        if soil == "sandy": score += 2
        if scarcity == "high": score += 2
        if agri >= 50: score += 1

    elif method == "Johad":
        if rainfall < 1000: score += 3
        if terrain in {"plain", "plateau"}: score += 2
        if scarcity == "high": score += 2
        if water_table >= 20: score += 1
        if soil in {"sandy", "alluvial"}: score += 1

    elif method == "Kund":
        if rainfall < 900: score += 3
        if scarcity == "high": score += 3
        if soil == "sandy": score += 2
        if terrain in {"plain", "plateau"}: score += 1
        if state in {"rajasthan", "gujarat"}: score += 2

    elif method == "Ahar-Pyne":
        if state == "bihar": score += 5
        if rainfall >= 700: score += 1
        if agri >= 50: score += 2
        if terrain == "plain": score += 2
        if scarcity in {"medium", "high"}: score += 1

    elif method == "Bamboo Drip":
        if state in {"odisha", "karnataka"}: score += 1
        if terrain == "hill": score += 3
        if agri >= 40: score += 1
        if rainfall >= 1200: score += 2
        if scarcity in {"medium", "high"}: score += 1

    elif method == "Surangam":
        if state == "karnataka": score += 3
        if terrain == "hill": score += 3
        if soil == "laterite": score += 3
        if water_table >= 15: score += 1

    elif method in {"Stepwell", "Baoli"}:
        if water_table < 20: score += 3
        if rainfall >= 700: score += 1
        if terrain in {"plain", "plateau"}: score += 2
        if scarcity in {"medium", "high"}: score += 2
        if method == "Baoli" and state in {"rajasthan", "gujarat", "madhya pradesh", "maharashtra"}:
            score += 2
        if method == "Stepwell" and state in {"gujarat", "rajasthan"}:
            score += 2

    return score

def recommend(row: Dict) -> Tuple[str, List[Tuple[str, float]]]:
    scores = {m: _score(m, row) for m in METHOD_INFO}
    ranking = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return ranking[0][0], ranking

def explain(method: str) -> Dict:
    return METHOD_INFO[method]
