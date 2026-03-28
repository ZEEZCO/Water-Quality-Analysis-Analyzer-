import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

STANDARDS = {
    "ph": (6.5, 8.5),
    "turbidity": (0, 5),
    "tds": (0, 500),
    "hardness": (0, 200),
    "chloride": (0, 250),
    "sulfate": (0, 250),
    "phosphate": (0, 0.3),
    "fluoride": (0, 1.5),
    "iron": (0, 0.3),
    "manganese": (0, 0.1),
    "copper": (0, 2.0),
    "zinc": (0, 3.0),
    "lead": (0, 0.01),
    "cadmium": (0, 0.003),
    "chromium": (0, 0.05),
    "nickel": (0, 0.07),
    "ammonia": (0, 0.5),
    "nitrate": (0, 50),
    "nitrite": (0, 0.2),
    "phosphorus": (0, 0.1),
    "bod": (0, 3),
    "cod": (0, 10),
    "total_coliforms": (0, 100),
    "fecal_coliforms": (0, 100),
    "ecoli": (0, 100)
}

def analyze(data):
    results = {}
    recommendations = []

    for param, value in data.items():
        min_val, max_val = STANDARDS[param]

        if value < min_val:
            results[param] = "Below Standard"
            recommendations.append(f"Increase {param} level.")
        elif value > max_val:
            results[param] = "Above Standard"
            recommendations.append(f"Reduce {param} level.")
        else:
            results[param] = (f"Within Standard")

    return results, recommendations

@app.route('/analyze', methods=['POST'])
def analyze_water():
    data = request.json
    results, recommendations = analyze(data)

    return jsonify({
        "results": results,
        "recommendations": recommendations
    })

if __name__ == "__main__":
    app.run(debug=True)

