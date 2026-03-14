from flask import Flask,render_template,request,redirect,url_for

import mysql.connector
app=Flask(__name__)
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="gestion_scolaire"
    )
@app.route('/')
def index():
    db=get_db()
    cur=db.cursor(dictionary=True)
    cur.execute("""
                    SELECT e.id, e.nom,e.prenom, s.nom_salle 
                    FROM eleves e
                    JOIN salles s ON e.salle_id=s.id """) #eleves e :on prend la table eleve comme e
    eleves=cur.fetchall()
    return render_template("index.html",eleves=eleves)

#route pour ajouter un eleve
@app.route("/ajouter_eleve",methods=['GET','POST'])
def ajouter_eleve():
    db=get_db()
    cur=db.cursor(dictionary=True)
    cur.execute("SELECT * FROM salles")
    salles=cur.fetchall()
    if request.method =='POST':
        nom=request.form['nom']
        prenom=request.form['prenom']
        salles_id=request.form['salle_id']
        cur.execute("INSERT INTO eleves (nom,prenom,salle_id) VALUES (%s,%s,%s)",(nom,prenom,salles_id))
        db.commit()
        return redirect(url_for('index'))
    return render_template('ajouter_eleve.html',salles=salles)

#route pour les cours
@app.route("/cours")
def afficher_cours():
    db=get_db()
    cur=db.cursor(dictionary=True)
    cur.execute(" SELECT * FROM cours")
    cours=cur.fetchall()
    return render_template('cours.html',cours=cours)
# route pour afficher les notes par eleve

@app.route("/notes/<int:eleve_id>")
def afficher_notes(eleve_id):
    db=get_db()
    cur=db.cursor(dictionary=True)
    cur.execute("""
                    SELECT c.nom_cours,n.note
                    FROM notes n
                    JOIN cours c ON n.cours_id=c.id
                    WHERE n.eleve_id=%s 
                    """, (eleve_id,))
    notes=cur.fetchall()
    return render_template('notes.html',notes=notes)

#route pour  ajouter les cours
@app.route("/ajouter_cours",methods=['GET','POST'])
def ajouter_cours():
   
    if request.method == 'POST':
        db=get_db()
        cur=db.cursor()
        nom_cours =  [request.form['nom_cours']] 
        cur.execute("INSERT INTO cours (nom_cours) VALUES (%s)",(nom_cours))
        db.commit()
        return redirect(url_for("index"))
    return render_template("ajouter_cours.html")
#routes pour les notes
@app.route("/ajouter_note",methods=["GET","POST"])
def ajouter_notes():
    db=get_db()
    cur=db.cursor(dictionary=True)
    cur.execute( " SELECT * FROM eleves " )
    eleves = cur.fetchall
    cours=cur.fetchall
    if request.method =='POST':
        eleve_id=request.form['eleves_id']
        cours_id=request.form['cours_id']
        note = request.form['note']
        cur.execute("INSERT INTO eleves (eleve_id, cours_id ,note) VALUES (%s,%s,%s)",(eleve_id,cours_id,note))
        db.commit()
        return redirect(url_for('index'))
    return render_template("ajouter_note.html",eleves=eleves,cours=cours)

if __name__=="__main__":
    app.run(debug=True)
    
