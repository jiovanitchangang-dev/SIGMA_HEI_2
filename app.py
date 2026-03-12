from flask import Flask

app = Flask("__name__")
@app.route('/')
def accueil():
    return "<h1>Bonjour tout le monde ! moi c'est Jiovani</h1><p>Ma première application Flask.</p><p>Je suis heureux de te rencontrer</p>"

@app.route('/contact')
def contact():
 return "<h2>Contactez-moi</h2><p>Email: jiovanitchangang@gmail.com</p>"

@app.route('/utilisateur/<nom>')
def profil_utilisateur(nom):
 return f"<h1>Profil de {nom}</h1>"

if __name__ == '__main__':
 app.run(debug=True)