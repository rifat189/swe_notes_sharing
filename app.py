from flask import Flask, render_template, request, jsonify
from repository import NoteRepository
import html
import os

app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))
repo = NoteRepository()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/notes', methods=['GET'])
def api_get_notes():
    return jsonify(repo.get_notes())

@app.route('/api/notes', methods=['POST'])
def api_add_note():
    data = request.get_json() or {}
    text = data.get('text', '').strip()

    if not text:
        return jsonify({'detail': 'Empty note not allowed'}), 400
    if len(text) > 300:
        return jsonify({'detail': 'Max 300 characters allowed'}), 400

    text = html.escape(text)
    try:
        note = repo.add_note(text)
        return jsonify(note), 201
    except ValueError as e:
        return jsonify({'detail': str(e)}), 400

@app.route('/api/notes/<int:note_id>', methods=['DELETE'])
def api_delete_note(note_id):
    deleted = repo.delete_note(note_id)
    if deleted:
        return jsonify({'detail': 'deleted'})
    return jsonify({'detail': 'not found'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
