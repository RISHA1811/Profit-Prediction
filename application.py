import pickle
from flask import Flask, request, jsonify, render_template
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

application = Flask(__name__)
app=application

ridge_model=pickle.load(open('model/ridge.pkl','rb'))
standard_scaler=pickle.load(open('model/scaler.pkl','rb'))


@app.route('/')
def index():
    return render_template('index.html')

@app.route("/sales",methods=['POST','GET'])
def sales_predict():
    if request.method=='POST':
        year=float(request.form.get('year'))
        quantity=float(request.form.get('Quantity'))
        sales=float(request.form.get('Sales'))
        Month=float(request.form.get('Month'))
        Day=float(request.form.get('Day'))
        Category=float(request.form.get('Category'))
        Region=float(request.form.get('Region'))
        new_data_scaled=standard_scaler.transform([[year,quantity,sales,Month,Day,Category,Region]])
        result=ridge_model.predict(new_data_scaled)
        return render_template('prediction.html',results=result[0])
    else:
        return render_template('index.html')


if __name__=='__main__':
    app.run(host='0.0.0.0',port=8000)
