from flask import Flask, request, redirect, url_for, render_template
import os
import  mysql.connector
from dotenv import load_dotenv


load_dotenv()

db=mysql.connector.connect(
    host= os.getenv("host"),
    user= os.getenv("user"),
    password= os.getenv("password"),
    database= os.getenv("database")
)
print("database connected successfully")

if db.is_connected():
    print("Mysql is connected")

app = Flask(__name__)

@app.route("/")
def home():
    cursor=db.cursor(dictionary=True)
    cursor.execute("select * from task")
    tasks = cursor.fetchall()
    cursor.close()

    return render_template ("index.html", tasks=tasks)

#add-task
@app.route("/add-task", methods=["POST"])
def add_task():
    task_name = request.form.get("task","").strip()

    if not task_name:
        return redirect(url_for("home"))

    if task_name:
        cursor = db.cursor()
        cursor.execute("insert into task (name, completed) values(%s, %s)", (task_name, False))
        db.commit()
        cursor.close()

 

    return redirect(url_for("home"))  

#modify-task
@app.route("/complete-task/<int:task_id>")
def complete_task(task_id):
    
       cursor = db.cursor()
       cursor.execute("Update task set completed=%s where id=%s",(True, task_id))
       db.commit()
       cursor.close()


       return redirect(url_for("home"))  

#delete-task
@app.route("/delete-task/<int:task_id>")
def delete_task(task_id):
    
   cursor = db.cursor()
   cursor.execute("delete from task where id =%s",(task_id,))
   db.commit()
   cursor.close()

   return redirect(url_for("home"))  


if __name__ == "__main__":
    app.run(debug=True) 
