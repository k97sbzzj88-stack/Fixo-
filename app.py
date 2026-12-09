
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta name="viewport"
        content="width=device-width, initial-scale=1.0">
        <title>Fixo! - Football Stats</title>
        <style>
            body {
                background: #101827;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 30px;
            }
            h1 {
                color: #22c55e;
                font-size: 45px;
            }
            .card {
                background: #1e293b;
                padding: 20px;
                border-radius: 15px;
                margin: 15px auto;
                max-width: 400px;
            }
            a {
                color: #22c55e;
                text-decoration: none;
            }
        </style>
    </head>
    <body>
        <h1>FIXO!</h1>
        <p>O futebol em números.</p>

        <div class="card">
            <h2>⚽ Jogadores</h2>
            <p>Estatísticas de jogadores.</p>
            <a href="#">Explorar jogadores</a>
        </div>

        <div class="card">
            <h2>🏆 Times</h2>
            <p>Estatísticas dos clubes.</p>
            <a href="#">Explorar times</a>
        </div>

        <p>FIXO! Football Statistics © 2026</p>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(debug=True)
