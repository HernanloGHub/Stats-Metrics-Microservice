from flask import Flask, jsonify, request

app = Flask(__name__)

DECIMAL_PLACES = 2


def is_valid_number(item):
    if isinstance(item, bool):
        return False
    return isinstance(item, (int, float))


def all_items_are_numbers(values):
    for item in values:
        if not is_valid_number(item):
            return False
    return True


def validate_request_data(data):
    if data is None or "values" not in data:
        return None, "Please send JSON with a 'values' list."
    values = data["values"]
    if not isinstance(values, list) or len(values) == 0:
        return None, "'values' must be a non-empty list."
    if not all_items_are_numbers(values):
        return None, "All items in 'values' must be numbers."
    return values, None


def calculate_percentages(values, total):
    percentages = []
    for number in values:
        if total == 0:
            percentages.append(0.0)
        else:
            percent = round((number / total) * 100, DECIMAL_PLACES)
            percentages.append(percent)
    return percentages


def build_stats_response(values):
    count = len(values)
    total = round(sum(values), DECIMAL_PLACES)
    average = round(total / count, DECIMAL_PLACES)
    percentages = calculate_percentages(values, total)
    return {
        "count": count,
        "total": total,
        "average": average,
        "percentages": percentages,
    }


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"}), 200


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True)
    values, error_message = validate_request_data(data)
    if error_message is not None:
        return jsonify({"error": error_message}), 400
    stats = build_stats_response(values)
    return jsonify(stats), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)