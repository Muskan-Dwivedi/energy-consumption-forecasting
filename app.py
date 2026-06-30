from flask import Flask,url_for,request,render_template
import joblib
model = joblib.load(r"C:\Users\HP\OneDrive\Desktop\project\model_rfr.lb")
app = Flask(__name__)
@app.route('/')


# @app.route('/index')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/project')
def project():
    return render_template('project.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/history')
def history():
    return render_template('history.html')

@app.route('/project',methods = ['GET','POST'])
def predict():
    if request.method =='POST':

        country=request.form['country']
        avg_temperature	=float(request.form['avg_temperature'])
        humidity=float(request.form['humidity'])
        co2_emission=float(request.form['co2_emission'])
        urban_population=float(request.form['urban_population'])
        industrial_activity_index=float(request.form['industrial_activity_index'])
        energy_price=float(request.form['energy_price'])

        coun_dict={'Germany':1,         'France':2,    'Netherlands':3,          'Italy':4,
          'Spain':5,         'Sweden':6,         'Norway':7,         'Poland':8,
         'Turkey':9, 'United Kingdom':10,  'United States':11,         'Canada':12,
         'Brazil':13,          'India':14,          'China':15,          'Japan':16,
      'Australia':17,   'South Africa':18}
        
        country=coun_dict.get(country)
    
        prediction= model.predict([[country,avg_temperature,humidity,co2_emission,urban_population,industrial_activity_index,energy_price]])
        pred= int(round(prediction[0]))
        print("predict>>:-",pred)

    return render_template('project.html',prediction=pred)


if __name__=="__main__":
    app.run(debug=True) 
