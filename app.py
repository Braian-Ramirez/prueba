from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Habilitar CORS para evitar problemas si usas un frontend

# Lista de tareas en memoria
tasks = []
task_id_counter = 1

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def create_task():
    # silent=True evita errores si el JSON es inválido o falta el header
    data = request.get_json(silent=True)
    
    if not data or 'title' not in data:
        return jsonify({'error': 'Se requiere el campo "title" y el cuerpo debe ser JSON'}), 400
    
    global task_id_counter
    task = {
        'id': task_id_counter,
        'title': data['title'],
        'description': data.get('description', ''),
        'done': data.get('done', False)
    }
    tasks.append(task)
    task_id_counter += 1
    return jsonify(task), 201

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'error': 'Cuerpo JSON requerido'}), 400

    task = next((t for t in tasks if t['id'] == task_id), None)
    if not task:
        return jsonify({'error': 'Tarea no encontrada'}), 404
    
    # Actualización selectiva (si no viene un campo, se mantiene el actual)
    task['title'] = data.get('title', task['title'])
    task['description'] = data.get('description', task['description'])
    task['done'] = data.get('done', task['done'])
    
    return jsonify(task)

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    task = next((t for t in tasks if t['id'] == task_id), None)
    if not task:
        return jsonify({'error': 'Tarea no encontrada'}), 404
    
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({'message': 'Tarea eliminada'}), 200

if __name__ == '__main__':
    # Ejecutamos en el puerto 5000 con debug activado
    app.run(debug=True, port=5000)
