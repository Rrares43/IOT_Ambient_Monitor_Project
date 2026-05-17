from flask import Flask, request, jsonify, render_template , render_template_string

app = Flask(__name__)

date_senzori = {
    "temp" : "--",
    "hum" : "--",
    "lux" : "--",
    "stare" : "Asteptare",
    "melodie" : "Nicio selectie",
    "actualizat": False
} 

@app.route('/')
@app.route('/index.html')
def index():
    return render_template("index.html", date=date_senzori)

@app.route('/monitorizare.html')
def monitorizare():
    return render_template("monitorizare.html", date=date_senzori)

@app.route('/descriere.html')
def descriere():
    return render_template('descriere.html')

@app.route('/componente.html')
def componente():
    return render_template('componente.html')

@app.route('/algoritm.html')
def algoritm():
    return render_template('algoritm.html')

@app.route('/primeste-date', methods=['POST'])
def primeste_date():
    global date_senzori
    date_noi = request.get_json()
    
    if date_noi:
        date_senzori["temperature"] = date_noi.get("temperatura", 0)
        date_senzori["humidity"] = date_noi.get("umiditate", 0)
        date_senzori["light"] = date_noi.get("lumina", 0)
        
        date_senzori["actualizat"] = True
        
        temp = float(date_noi.get("temperatura", 0))
        hum = float(date_noi.get("umiditate", 0))
        lux = float(date_noi.get("lumina", 0))
        
        track_id = 1
        
        if temp > 29 or hum > 65:
            track_id = 2
        elif lux < 250 and 20 <= temp <= 26:
            track_id = 1
        elif 250 <= lux <= 550 and hum <= 60:
            track_id = 2 
        elif lux > 550 and temp >= 24:
            track_id = 3 
        
        print(f"Date actualizate, AI a ales melodia {track_id} pentru temperatura {temp}, umiditate {hum} și lumină {lux}")    
        return str(track_id), 200
    else:
        return "Date invalide", 400

@app.route('/api/date-curente', methods=['GET'])
def date_curente():
    return jsonify(date_senzori);

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)