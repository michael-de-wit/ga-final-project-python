from flask import Flask, redirect, request, session, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.secret_key = os.urandom(24)

CLIENT_ID = os.getenv("OURA_CLIENT_ID")
CLIENT_SECRET = os.getenv("OURA_CLIENT_SECRET")
REDIRECT_URI = "http://localhost:8080/callback"

@app.route('/')
def index():
    return '<a href="/login">Connect Oura Ring</a>'

@app.route('/login')
def login():
    auth_url = (
        f"https://cloud.ouraring.com/oauth/authorize?"
        f"client_id={CLIENT_ID}&"
        f"redirect_uri={REDIRECT_URI}&"
        f"response_type=code&"
        f"scope=daily heartrate personal"
    )
    return redirect(auth_url)

@app.route('/callback')
def callback():
    code = request.args.get('code')

    # Exchange code for token
    token_response = requests.post(
        "https://api.ouraring.com/oauth/token",
        data={
            "grant_type": "authorization_code",
            "code": code,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "redirect_uri": REDIRECT_URI
        }
    )

    tokens = token_response.json()
    session['access_token'] = tokens['access_token']
    session['refresh_token'] = tokens['refresh_token']

    return redirect('/sleep')

@app.route('/sleep')
def sleep():
    access_token = session.get('access_token')

    response = requests.get(
        "https://api.ouraring.com/v2/usercollection/sleep",
        headers={"Authorization": f"Bearer {access_token}"},
        params={"start_date": "2025-12-01", "end_date": "2025-12-17"}
    )

    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True, port=8080)
