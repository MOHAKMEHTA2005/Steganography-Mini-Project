# Python Steganography App

## Setup

1. Create and activate a virtual environment:
   \\\ash
   python -m venv venv
   .\\venv\\Scripts\\activate
   \\\

2. Install dependencies:
   \\\ash
   cd backend
   pip install -r requirements.txt
   \\\

## Running the Application

1. Start the backend server:
   \\\ash
   cd backend
   python app.py
   \\\

2. In a new terminal, start the frontend server:
   \\\ash
   cd frontend
   python server.py
   \\\

3. Open your browser and go to: http://localhost:3000

## Features

- **Encode**: Hide a secret message in an image
- **Decode**: Extract a hidden message from an image
- Simple drag-and-drop interface
- No data is stored on the server
