import os
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import cv2
import numpy as np
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)
app.config['UPLOAD_FOLDER'] = os.getenv('UPLOAD_FOLDER', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def message_to_binary(message):
    return ''.join(format(ord(char), '08b') for char in message)

def binary_to_message(binary):
    return ''.join(chr(int(binary[i:i+8], 2)) for i in range(0, len(binary), 8))

@app.route('/api/encode', methods=['POST'])
def encode():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    message = request.form.get('message', '') + '####'
    
    if not message:
        return jsonify({'error': 'No message provided'}), 400
    
    img_array = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    
    binary_message = message_to_binary(message)
    data_index = 0
    
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            for k in range(3):
                if data_index < len(binary_message):
                    img[i,j,k] = (img[i,j,k] & 0xFE) | int(binary_message[data_index])
                    data_index += 1
                else:
                    break
    
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'encoded.png')
    cv2.imwrite(output_path, img)
    return send_file(output_path, mimetype='image/png')

@app.route('/api/decode', methods=['POST'])
def decode():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['image']
    img_array = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    
    binary_message = ''
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            for k in range(3):
                binary_message += str(img[i,j,k] & 1)
    
    message = binary_to_message(binary_message)
    if '####' in message:
        return jsonify({'message': message.split('####')[0]})
    return jsonify({'error': 'No hidden message found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001)
