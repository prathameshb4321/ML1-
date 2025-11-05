from flask import Flask, request,render_template, redirect, url_for , session
from forms import RegistrationForm
from ml import process_input  # Import the function from ml.py

# from routes.ml import pred 
app = Flask(__name__)
app.secret_key = "secret-key"



@app.route("/" ,methods = ["GET","POST"])
def login():
       form = RegistrationForm()
    #    if request.method == "POST":
       if form.validate_on_submit():
           val1= request.form.get('val1')
           val2= request.form.get('val2')
           val3= request.form.get('val3')
           val4= request.form.get('val4')
           val5= request.form.get('val5')
           val6= request.form.get('val6')
           val7= request.form.get('val7')
           val8= request.form.get('val8')
           val9= request.form.get('val9')
           
           session['val1']=val1
           session['val2']=val2
           session['val3']=val3
           session['val4']=val4
           session['val5']=val5
           session['val6']=val6
           session['val7']=val7
           session['val8']=val8
           session['val9']=val9
           
              
            # Send data to ml.py function
          
           pred = process_input( val1,val2,val3 ,val4 ,val5 ,val6 ,val7 ,val8,val9)
           session['pred'] = pred
           return redirect(url_for("thanku"))
       return render_template("login.html",form=form)
   

@app.route("/thanku")
def thanku():
    pred = session.get('pred')
    val1 = session.get('val1')
    val2 = session.get('val2')
    val3 = session.get('val3')
    val4 = session.get('val4')
    val5 = session.get('val5')
    val6 = session.get('val6')
    val7 = session.get('val7')
    val8 = session.get('val8')
    val9 = session.get('val9')
    
   #  list1=[pred,val1]
    return render_template("thanku.html",val1 =val1,val2 =val2 ,val3 = val3 , val4 = val4, val5 =val5 ,val6 = val6 ,val7 = val7 ,val8 =val8,val9 = val9 ,pred = pred)   
   
   
           
           
        
        