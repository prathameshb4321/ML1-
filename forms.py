
from flask_wtf import FlaskForm
from wtforms import StringField , PasswordField , SubmitField
from wtforms.validators import DataRequired , Email , Length
  

class RegistrationForm(FlaskForm):
    val1 = StringField("District_Name" , validators=[DataRequired()])     # custom msg error passing 
    val2 = StringField("Soil_color" , validators=[DataRequired()])
    val3 = StringField("Nitrogen" , validators=[DataRequired()])
    val4 = StringField("Phosphorus" , validators=[DataRequired()])
    val5 = StringField("Potassium" , validators=[DataRequired()])
    val6 = StringField("pH" , validators=[DataRequired()])
    val7 = StringField("Rainfall" , validators=[DataRequired()])              
    val8 = StringField("Temperature" , validators=[DataRequired()])
    val9 = StringField("Crop" , validators=[DataRequired()])
   
    submit =  SubmitField("Enter")
    
