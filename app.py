from flask import Flask, request, jsonify

app = Flask(__name__)

tickets = []
ticket_id_counter = 1

@app.route('/tickets', methods=['POST'])
def submit_ticket():
    global ticket_id_counter
    data = request.get_json()
    
    if not all(k in data for k in ['email', 'issue', 'priority']):
        return jsonify({"error": "Missing required fields: email, issue, priority"}), 400
    
    new_ticket = {
        "id": ticket_id_counter,
        "email": data['email'],
        "issue": data['issue'],
        "priority": data['priority'],
        "resolved": False
    }
    tickets.append(new_ticket)
    ticket_id_counter += 1
    return jsonify(new_ticket), 201

@app.route('/tickets', methods=['GET'])
def get_tickets():
    return jsonify(tickets)

@app.route('/tickets/<int:ticket_id>', methods=['PUT'])
def resolve_ticket(ticket_id):
    ticket = next((t for t in tickets if t['id'] == ticket_id), None)
    if not ticket:
        return jsonify({"error": "Ticket not found"}), 404
    
    data = request.get_json()
    if data and data.get('resolved') is True:
        ticket['resolved'] = True
        return jsonify({"message": "Ticket closed"}), 200
    
    return jsonify({"error": "Invalid request. To resolve, send {'resolved': true}"}), 400

if __name__ == '__main__':
    app.run(debug=True)