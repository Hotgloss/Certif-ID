from flask import Flask, render_template, request, redirect, url_for
from logic.identity import generate_cid
from logic.crypto_tool import create_hash

app = Flask(__name__)

# Simulation d'une base de données temporaire
db_users = {} 
db_documents = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_id', methods=['POST'])
def generate_id():
    new_id = generate_cid()
    # On pourrait enregistrer l'utilisateur ici
    return render_template('index.html', user_id=new_id)

@app.route('/issuer')
def issuer():
    return render_template('issuer.html')

@app.route('/issue_doc', methods=['POST'])
def issue_doc():
    user_id = request.form.get('user_id')
    doc_type = request.form.get('doc_type')
    detail = request.form.get('detail')
    
    # Création du hash (Preuve cryptographique)
    proof = create_hash(f"{user_id}{doc_type}{detail}")
    
    db_documents.append({
        'user_id': user_id,
        'type': doc_type,
        'detail': detail,
        'proof': proof
    })
    return redirect(url_for('wallet', user_id=user_id))

@app.route('/wallet', methods=['GET', 'POST'])
def wallet():
    user_id = None
    user_docs = []
    
    if request.method == 'POST':
        # L'utilisateur entre son ID dans le formulaire de connexion
        user_id = request.form.get('user_id')
    else:
        # Ou il vient d'une redirection après génération
        user_id = request.args.get('user_id')

    if user_id:
        # On récupère les documents liés à cet ID uniquement
        user_docs = [d for d in db_documents if d['user_id'] == user_id]
        return render_template('wallet.html', user_id=user_id, docs=user_docs)
    
    # Si pas d'ID, on affiche juste la page de connexion au wallet
    return render_template('wallet_login.html')

@app.route('/verify')
def verify():
    return render_template('verify.html')

if __name__ == '__main__':
    app.run(debug=True)