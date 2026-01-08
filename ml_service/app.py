# ml_service/app.py
#from flask import Flask, request, jsonify

#app = Flask(__name__)

# Ngưỡng cảnh báo: nếu số lần đăng nhập thất bại > 5 --> anomaly
#THRESHOLD = 5

#@app.route("/predict", methods=["POST"])
#def predict():
#    try:
#        data = request.get_json()
#        failure_count = int(data.get("failure_count", 0))
#        prediction = "anomaly" if failure_count > THRESHOLD else "normal"
#        return jsonify({"prediction": prediction})
#    except Exception as e:
#        return jsonify({"prediction": "error", "detail": str(e)}), 400#

#if __name__ == "__main__":
#    app.run(host="0.0.0.0", port=5000)



from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    try:
	app.logger.info(f"Raw data: {request.data}")

        data = request.get_json()

        username = data.get("username")
        src_ip = data.get("src_ip")
        failure_count = data.get("failure_count", 0)

        if not username or not src_ip:
            return jsonify({"result": "invalid_input"}), 400

        # Simple prediction logic
        if src_ip.startswith("10.0.") or failure_count >= 3:
            return jsonify({"result": "suspicious"})
        else:
            return jsonify({"result": "normal"})
    except Exception as e:
        app.logger.error(f"Error during prediction: {e}")
        return jsonify({"result": "error"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
