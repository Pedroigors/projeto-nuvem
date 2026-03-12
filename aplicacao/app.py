import flask
import mysql.connector

app = flask.Flask(__name__)

def conectar_banco():
    return mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="connectedu"
    )

@app.route("/")
def index():
    conn = conectar_banco()
    cursor = conn.cursor()

    cursor.execute("SELECT nome, turma FROM aluno")
    alunos = cursor.fetchall()

    cursor.close()
    conn.close()

    html = "<h1>Alunos do ConnectEdu</h1>"

    for aluno in alunos:
        html += f"<p>{aluno[0]} - Turma {aluno[1]}</p>"

    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0")