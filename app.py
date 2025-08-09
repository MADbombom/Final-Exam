from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.secret_key = 'big d'

db = SQLAlchemy(app)


class User(db.Model):
  id = db.Column(db.Integer, primary_key = True)
  username = db.Column(db.String(80), unique = True, nullable = False)
  password = db.Column(db.String(120), nullable = False)

  def __repr__(self):
     return '<User %r>' % self.username


#################



@app.route('/', methods = ['GET', 'POST'])

def main():
    
  if "username" in session:
    return render_template("index.html", username = session['username'])
  
  return render_template("register.html")



@app.route('/register', methods = ['GET', 'POST'])

def register():
  
  if request.method == 'GET':
    
    return render_template('register.html')

  taken_username = request.form.get('username')
  taken_password = request.form.get('password')
  taken_confirmed_password = request.form.get('confirm-password')

  if taken_password != taken_confirmed_password:
    #reject

    return render_template("register.html", message = ["Please give matching passwords"])
  
  else:
    #create user

    new_user = User(username = taken_username, password = taken_password)
    
    #add to database
    db.session.add(new_user)
    db.session.commit()

    # sign in thing

    session["username"] = taken_username

    return redirect('/')
  

#Login 

@app.route('/login', methods = ['GET', 'POST'])

def login():

  if request.method == "GET":

    return render_template("login.html")
  
  else:

    taken_username = request.form.get('username')
    taken_password = request.form.get('password')
    
    user = User.query.filter_by(username=taken_username).first()
    
   
    if user and (taken_password == user.password):
      
      # the "sign in thing"
      session['username'] = taken_username
      return redirect("/")
        
    else:

      return render_template("login.html", message = ["Either password or username is incorrect"])


@app.route('/logout')

def logout():

    return render_template("register.html")
  


with app.app_context():
  db.create_all()


if __name__ == '__main__':
  app.run()