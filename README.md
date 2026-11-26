# CropSense Pro

CropSense Pro is a smart farming web app that helps farmers monitor, diagnose, and cultivate their crops. It includes plant disease detection from leaf images, crop-specific pages, and a training module.

## Features

- **Disease detection:** Upload a photo of a plant leaf and the Python model predicts the disease.
- **Crop guides:** Information pages for crops such as cardamom, banana, coffee, rice, rubber, tea, black pepper, and coconut.
- **User accounts:** Register and log in before accessing the dashboard.
- **Farmer dashboard:** Select a farming profile and access tools from one place.
- **Demo:** A walkthrough of how the app works.

## Tech Stack

- **Frontend:** HTML, CSS (Tailwind-style utility classes), JavaScript
- **Backend:** Node.js, Express
- **Disease detection:** Python, TensorFlow/Keras (`plant_disease_model.keras`)

## Project Structure

```
cropsensepro/
├── backend/            # Node.js server (server.js, package.json, .env)
├── plantapp/           # Python disease detection app (main.py, model, requirements.txt)
├── *.html              # Website pages (index, crops, login, register, dashboard, etc.)
├── style.css           # Styles
├── script .js          # Frontend scripts
└── README.md
```

## Getting Started

### Prerequisites

- [Node.js](https://nodejs.org/) (includes npm)
- [Python 3.10+](https://www.python.org/)
- [Git](https://git-scm.com/)

### 1. Clone the repository

```bash
git clone https://github.com/reshma-0708/cropsensepro.git
cd cropsensepro
```

### 2. Set up the Node.js backend

```bash
cd backend
npm install
```

Create a `.env` file inside `backend/` for your secret settings. This file is not included in the repository. For example:

```
PORT=3000
```

Start the server:

```bash
node server.js
```

### 3. Set up the Python disease detection app

```bash
cd plantapp
python -m venv venv
venv\Scripts\activate        # On Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Run the app:

```bash
python main.py
```

### 4. Open the website

Open `index.html` in your browser, or visit the address the server prints in the terminal.

## Notes

- `node_modules/`, `venv/`, and `.env` are excluded from Git using `.gitignore`. Install them again on your own machine using the steps above.
- The trained model file `plant_disease_model.keras` is included so the detection feature works without retraining.

## Future Improvements

- Connect the login system to a database
- Add more crops and diseases
- Show treatment suggestions after a diagnosis
- Improve mobile layout

## Author

**Reshma Reji**
GitHub: [@reshma-0708](https://github.com/reshma-0708)
