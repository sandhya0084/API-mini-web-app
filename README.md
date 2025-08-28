🌐 API-Driven Mini Web App

This is a full-stack mini web application that demonstrates how to fetch data from a public API, store it in a database, and display it on a simple dashboard.

It is built as part of an assignment/project to showcase skills in API integration, backend development (Flask), database handling, and frontend rendering.

📌 Project Overview

The application allows a user to:

Enter a keyword in a search form.

Fetch related data from a public API (GitHub Repositories API in this project).

Store results in a local SQLite database.

Display the stored results on a clean dashboard with links.

This project highlights API-driven development and serves as a simple template for larger projects.

📂 Project Structure
API-Driven-Mini-Web-App/
│── app.py               # Flask backend + routes
│── requirements.txt     # Dependencies
│── data.db              # SQLite database (auto-created)
│── templates/           # HTML templates
│    │── index.html      # Search form page
│    │── dashboard.html  # Dashboard page for results
│── static/              # (optional) CSS or JS files

⚙️ Features

🔎 Search GitHub repositories by keyword

🌐 Fetch data using GitHub’s Public REST API

💾 Database storage with SQLite

📊 Dashboard to display repository name, description, and GitHub link

✅ Error handling for API failures

🎨 Clean UI using HTML (can extend with Bootstrap)

🛠️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/API-Driven-Mini-Web-App.git
cd API-Driven-Mini-Web-App

2️⃣ Create Virtual Environment (recommended)
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Mac/Linux

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run the App
python app.py

5️⃣ Open in Browser

👉 http://127.0.0.1:5001

📊 Example Usage

Open the app in browser.

Enter keyword python.

App fetches top repositories from GitHub API.

Results are stored in data.db.

Dashboard shows repository list with clickable GitHub links.

📦 Requirements

Contents of requirements.txt:

flask
requests

🚀 Future Enhancements

🔐 User login & authentication

🌦️ Add multiple APIs (e.g., OpenWeather API)

🎨 Better UI with Bootstrap / React frontend

☁️ Deploy on free hosting platforms (Render, Vercel, or Netlify)

📷 Screenshots (Optional)

Add screenshots here after running the app

👩‍💻 Author

Chirumamilla Sandhya
📍 Chebrolu Engineering College

✨ If you like this project, feel free to ⭐ star the repository and share feedback!

