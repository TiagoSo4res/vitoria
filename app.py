from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def carta():
    nome = request.args.get('nome', '')
    
    dados_carta = {
        'remetente': 'Tiago',
        'destinatario': nome.upper() if nome else '',
        'data_atual': datetime.now().strftime('%d/%m/%Y'),
        'ano_atual': datetime.now().strftime('%Y')
    }
    
    return render_template('carta.html', **dados_carta)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)