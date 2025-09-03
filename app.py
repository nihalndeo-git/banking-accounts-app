from flask import Flask, request, jsonify

def create_app():
    app = Flask(__name__)
    app.config['JSON_SORT_KEYS'] = False

    # In-memory store (resets on restart)
    accounts = {}
    next_id = [1]

    @app.post('/accounts')
    def create_account():
        data = request.get_json(silent=True) or {}
        name = data.get('name')
        email = data.get('email')
        balance = data.get('balance', 0)
        if not name or not email:
            return jsonify({'error': 'name and email are required'}), 400
        _id = next_id[0]
        next_id[0] += 1
        accounts[_id] = {'id': _id, 'name': name, 'email': email, 'balance': balance}
        return jsonify(accounts[_id]), 201

    @app.get('/accounts')
    def list_accounts():
        return jsonify(list(accounts.values())), 200

    @app.get('/accounts/<int:acc_id>')
    def read_account(acc_id):
        acc = accounts.get(acc_id)
        if not acc:
            return jsonify({'error': 'not found'}), 404
        return jsonify(acc), 200

    @app.put('/accounts/<int:acc_id>')
    def update_account(acc_id):
        acc = accounts.get(acc_id)
        if not acc:
            return jsonify({'error': 'not found'}), 404
        data = request.get_json(silent=True) or {}
        for k in ['name', 'email', 'balance']:
            if k in data:
                acc[k] = data[k]
        return jsonify(acc), 200

    @app.delete('/accounts/<int:acc_id>')
    def delete_account(acc_id):
        if acc_id in accounts:
            del accounts[acc_id]
            return jsonify({'deleted': acc_id}), 200
        return jsonify({'error': 'not found'}), 404

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
