import config

# Agronomic Knowledge Base for Dataset Diseases
DISEASE_KNOWLEDGE_BASE = {
    # Apple
    "apple_scab": {
        "actions": [
            "Remove and destroy infected leaves and fruits to lower fungal spore load.",
            "Prune canopy branches to improve internal airflow and sunlight exposure.",
            "Avoid overhead leaf wetness during irrigation."
        ],
        "prevention": [
            "Apply approved preventative fungicides following local agricultural calendar guidance.",
            "Maintain clean orchard sanitation after harvest by raking fallen leaves.",
            "Avoid spraying immediately before rain."
        ],
        "severity": "Moderate to High"
    },
    "black_rot": {
        "actions": [
            "Prune out mummified fruit, dead twigs, and Cankerous branches.",
            "Sanitize pruning shears between cuts using a 70% alcohol solution.",
            "Improve orchard sanitation to eliminate overwintering spores."
        ],
        "prevention": [
            "Maintain good airflow across trees with proper canopy spacing.",
            "Follow locally approved fungicide protection sprays."
        ],
        "severity": "High"
    },
    "cedar_apple_rust": {
        "actions": [
            "Inspect nearby cedar or juniper trees for rust galls and remove galls if practical.",
            "Monitor leaves closely for orange/yellow rust spots."
        ],
        "prevention": [
            "Plant resistant apple varieties in high-risk locations.",
            "Apply labeled preventative fungicide during early leaf development."
        ],
        "severity": "Moderate"
    },

    # Corn
    "common_rust": {
        "actions": [
            "Monitor rust pustule coverage on lower and upper leaf canopies.",
            "Check field moisture and relative humidity levels."
        ],
        "prevention": [
            "Plant rust-resistant corn hybrids.",
            "Apply locally approved fungicide if disease pressure is high before tasseling."
        ],
        "severity": "Moderate"
    },
    "northern_leaf_blight": {
        "actions": [
            "Manage infected crop residue by tilling or deep incorporation.",
            "Avoid continuous corn cropping in fields with heavy leaf spot history."
        ],
        "prevention": [
            "Utilize resistant seed varieties.",
            "Rotate crops with non-host plants such as soybeans."
        ],
        "severity": "High"
    },
    "gray_leaf_spot": {
        "actions": [
            "Scout fields during warm, humid conditions.",
            "Manage field residue to reduce overwintering fungus."
        ],
        "prevention": [
            "Use crop rotation and resistant hybrids.",
            "Follow local extension advice on timing protective sprays."
        ],
        "severity": "Moderate to High"
    },

    # Grape
    "grape_black_rot": {
        "actions": [
            "Remove infected berries, mummies, and diseased shoot tips.",
            "Keep grape canopy open to maximize leaf drying after dew or rain."
        ],
        "prevention": [
            "Avoid prolonged leaf wetness with drip irrigation.",
            "Apply approved protective fungicides early in the growing season."
        ],
        "severity": "High"
    },
    "esca": {
        "actions": [
            "Remove severely affected vines or dead wood during dry winter pruning.",
            "Protect fresh pruning wounds with wound sealants."
        ],
        "prevention": [
            "Maintain vineyard sanitation.",
            "Consult local extension experts for trunk disease management."
        ],
        "severity": "High"
    },
    "leaf_blight": {
        "actions": [
            "Remove infected foliage and boost vineyard ventilation.",
            "Prune excess foliage to promote sunlight penetration."
        ],
        "prevention": [
            "Avoid overhead watering to limit leaf moisture.",
            "Use recommended preventative sprays when warm, damp weather is forecasted."
        ],
        "severity": "Moderate"
    },

    # Potato
    "potato_early_blight": {
        "actions": [
            "Remove lower infected foliage where practical.",
            "Maintain balanced plant vigor with adequate nitrogen/potassium fertility.",
            "Avoid splashing irrigation water onto lower leaves."
        ],
        "prevention": [
            "Mulch soil surface around plants.",
            "Follow locally approved fungicide recommendations when weather favors blight."
        ],
        "severity": "Moderate"
    },
    "potato_late_blight": {
        "actions": [
            "URGENT: Immediately monitor and isolate infected plant tissue.",
            "Remove infected foliage and burn/dispose far from potato field.",
            "Avoid prolonged leaf wetness and overhead sprinklers."
        ],
        "prevention": [
            "Contact local agricultural extension immediately if spreading rapidly.",
            "Apply protective fungicides before wet weather spells."
        ],
        "severity": "Critical"
    },

    # Tomato
    "bacterial_spot": {
        "actions": [
            "Do NOT handle wet foliage to avoid spreading bacterial spores.",
            "Remove severely infected plant material.",
            "Avoid overhead irrigation — switch to drip or soak hoses."
        ],
        "prevention": [
            "Sanitize tools and stakes with 70% isopropyl alcohol.",
            "Apply copper-based sprays if recommended by local extension guidance."
        ],
        "severity": "High"
    },
    "tomato_early_blight": {
        "actions": [
            "Remove infected lower leaves to slow upward disease progression.",
            "Improve plant canopy ventilation by staking plants.",
            "Apply organic mulch around plant bases to prevent soil-splash."
        ],
        "prevention": [
            "Avoid overhead watering.",
            "Rotate crops annually out of Solanaceous family."
        ],
        "severity": "Moderate"
    },
    "tomato_late_blight": {
        "actions": [
            "HIGH PRIORITY: Destroy infected tissue immediately.",
            "Avoid handling foliage when wet with dew or rain.",
            "Monitor forecast humidity and temperature closely."
        ],
        "prevention": [
            "Use disease-resistant certified seedlings.",
            "Apply preventative copper or approved fungicide sprays."
        ],
        "severity": "Critical"
    },
    "leaf_mold": {
        "actions": [
            "Improve greenhouse or garden ventilation to drop relative humidity below 85%.",
            "Prune lower foliage to promote air movement.",
            "Avoid overhead watering."
        ],
        "prevention": [
            "Plant resistant tomato varieties.",
            "Maintain wide plant spacing."
        ],
        "severity": "Moderate"
    },
    "septoria_leaf_spot": {
        "actions": [
            "Remove spotted lower leaves early.",
            "Mulch around tomato roots to prevent rain splash.",
            "Ensure plants are well-staked."
        ],
        "prevention": [
            "Practice 3-year crop rotation.",
            "Avoid working in garden when leaves are wet."
        ],
        "severity": "Moderate"
    },
    "spider_mites": {
        "actions": [
            "Inspect leaf undersides for fine webbing and tiny mites.",
            "Spray leaf undersides with strong water spray or insecticidal soap.",
            "Reduce plant drought stress with regular irrigation."
        ],
        "prevention": [
            "Encourage natural predators like ladybugs and predatory mites.",
            "Use approved miticides only if infestation reaches critical levels."
        ],
        "severity": "Moderate"
    },
    "target_spot": {
        "actions": [
            "Improve canopy airflow by pruning internal suckers.",
            "Remove infected leaf material.",
            "Avoid prolonged leaf wetness."
        ],
        "prevention": [
            "Use drip irrigation.",
            "Apply broad-spectrum preventative fungicides as recommended locally."
        ],
        "severity": "Moderate"
    },
    "tomato_yellow_leaf_curl_virus": {
        "actions": [
            "Control vector populations such as silverleaf whiteflies using yellow sticky traps or insecticidal soap.",
            "Remove severely stunted virus-infected plants to reduce vector source."
        ],
        "prevention": [
            "Use certified virus-free seedlings and insect-proof netting.",
            "Weed host plants around the crop border."
        ],
        "severity": "High"
    },
    "tomato_mosaic_virus": {
        "actions": [
            "Immediately remove and destroy infected mosaic plants.",
            "Sanitize hands and tools with soap and water after handling infected crops.",
            "Avoid tobacco use near tomato plants."
        ],
        "prevention": [
            "Use resistant tomato cultivars.",
            "Disinfect stakes and seedling trays thoroughly."
        ],
        "severity": "High"
    },

    # Powdery Mildew
    "powdery_mildew": {
        "actions": [
            "Improve airflow by pruning dense foliage.",
            "Avoid excessive nitrogen fertilizer which stimulates lush, susceptible leaves.",
            "Remove severely infected leaves."
        ],
        "prevention": [
            "Ensure full sun exposure.",
            "Apply sulfur or approved organic bio-fungicides at initial spot appearance."
        ],
        "severity": "Moderate"
    },

    # Citrus Greening
    "citrus_greening": {
        "actions": [
            "Monitor trees for asymmetrical yellow mottling on leaves.",
            "Control Asian Citrus Psyllid vector populations promptly.",
            "Consult local agricultural extension authorities — note that infected trees cannot be cured."
        ],
        "prevention": [
            "Plant only certified disease-free nursery trees.",
            "Maintain optimal tree nutrition to prolong tree vitality."
        ],
        "severity": "Critical"
    },

    # Healthy
    "healthy": {
        "actions": [
            "No immediate disease treatment required.",
            "Maintain regular crop monitoring, balanced irrigation, and field scouting."
        ],
        "prevention": [
            "Continue optimal crop nutrition, crop rotation, and weed control."
        ],
        "severity": "Normal"
    }
}

SAFE_DISCLAIMER = (
    "Disclaimer: This AI advisory provides general agronomic guidance based on leaf images and local weather. "
    "Use only products approved for this crop and disease in your region, and strictly follow product labels "
    "and local extension officer advice."
)


def get_advisory(prediction_result: dict, weather_result: dict) -> dict:
    """
    Combines disease prediction output and weather metrics to generate actionable advisory.
    """
    crop = prediction_result.get("crop", "Crop")
    disease = prediction_result.get("disease", "Condition")
    is_healthy = prediction_result.get("is_healthy", False)
    confidence = prediction_result.get("confidence", 0.0)
    raw_class = prediction_result.get("raw_class", "").lower()

    temp = weather_result.get("temperature", 25.0)
    humidity = weather_result.get("humidity", 65.0)
    rain_prob = weather_result.get("rain_probability", 20.0)
    wind = weather_result.get("wind_speed", 10.0)
    weather_cond = weather_result.get("weather_condition", "Mild Weather")

    # Match Knowledge Base Key
    matched_kb = None
    for kb_key, kb_val in DISEASE_KNOWLEDGE_BASE.items():
        if kb_key in raw_class or kb_key.replace("_", "") in raw_class.replace("_", ""):
            matched_kb = kb_val
            break

    if is_healthy:
        matched_kb = DISEASE_KNOWLEDGE_BASE["healthy"]

    if not matched_kb:
        if "bacterial" in raw_class:
            matched_kb = DISEASE_KNOWLEDGE_BASE["bacterial_spot"]
        elif "powdery_mildew" in raw_class:
            matched_kb = DISEASE_KNOWLEDGE_BASE["powdery_mildew"]
        else:
            matched_kb = {
                "actions": [
                    "Inspect affected foliage closely for lesions or discoloration.",
                    "Ensure adequate airflow and avoid prolonged leaf wetness."
                ],
                "prevention": [
                    "Practice regular field scouting and maintain weed sanitation."
                ],
                "severity": "Moderate"
            }

    severity = matched_kb["severity"]
    actions = list(matched_kb["actions"])
    prevention = list(matched_kb["prevention"])

    # Analyze Weather Conditions & Spraying Window
    weather_risk_points = []
    can_spray = True
    safe_window_msg = ""

    if rain_prob > 60.0:
        can_spray = False
        weather_risk_points.append(
            f"🌧 High Rain Risk ({rain_prob}% probability): Avoid spraying now — rain may wash treatment away."
        )
    elif rain_prob > 40.0:
        weather_risk_points.append(
            f"🌦 Moderate Rain Risk ({rain_prob}% probability): Check local radar before applying spray."
        )

    if wind > 20.0:
        can_spray = False
        weather_risk_points.append(
            f"💨 Strong Wind Warning ({wind} km/h): Wind is too strong for safe spraying. High spray drift risk!"
        )
    elif wind > 15.0:
        weather_risk_points.append(
            f"💨 Moderate Breeze ({wind} km/h): Use low-drift spray nozzles if applying treatment."
        )

    if humidity > 80.0 and not is_healthy:
        weather_risk_points.append(
            f"💧 High Humidity ({humidity}%): Prolonged moisture favors fungal and bacterial leaf disease."
        )

    if temp > 35.0:
        weather_risk_points.append(
            f"🌡 Extreme Heat ({temp}°C): Avoid midday chemical application to prevent crop phytotoxicity."
        )

    # Determine Safe Window
    if is_healthy:
        safe_window_msg = "Crop appears healthy. Continue normal maintenance and monitoring."
    elif can_spray and rain_prob < 30.0 and wind < 15.0:
        safe_window_msg = (
            "✅ Conditions look favorable for a treatment window over the next 24 hours, "
            "subject to product label and local agricultural guidance."
        )
    elif not can_spray:
        if rain_prob > 60.0 and wind > 20.0:
            safe_window_msg = "⛔ Unfavorable Window: High rain probability and strong winds. Postpone treatment."
        elif rain_prob > 60.0:
            safe_window_msg = "🌧 Unfavorable Window: Rain forecasted. Wait until leaves dry after rain stops."
        else:
            safe_window_msg = "💨 Unfavorable Window: Strong wind speeds. Wait for calmer morning/evening conditions."
    else:
        safe_window_msg = "⚠️ Marginally Favorable: Monitor weather updates before executing spraying."

    summary_text = (
        f"The leaf image is most consistent with {crop} — {disease} (AI confidence: {confidence}%). "
        f"Local weather in {weather_result.get('location', 'your area')} is currently {temp}°C with {humidity}% humidity."
    )

    return {
        "severity": severity,
        "summary": summary_text,
        "actions": actions,
        "prevention": prevention,
        "weather_risk_points": weather_risk_points,
        "safe_window": safe_window_msg,
        "can_spray": can_spray,
        "disclaimer": SAFE_DISCLAIMER
    }
