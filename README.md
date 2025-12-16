# Oura Ring OAuth Integration

A Flask application that integrates with the Oura Ring API using OAuth 2.0 authentication to retrieve sleep data.

## Features

- OAuth 2.0 authentication flow with Oura Ring
- Token exchange and session management
- Sleep data retrieval from Oura API v2

## Prerequisites

- Python 3.7+
- Oura Ring account
- Oura API credentials (Client ID and Client Secret)

## Setup

### 1. Get Oura API Credentials

1. Go to [Oura Cloud](https://cloud.ouraring.com/oauth/applications)
2. Create a new application
3. Set the redirect URI to: `http://localhost:5000/callback`
4. Note your Client ID and Client Secret

### 2. Install Dependencies

```bash
# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your Oura API credentials:

```
OURA_CLIENT_ID=your_actual_client_id
OURA_CLIENT_SECRET=your_actual_client_secret
```

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Click "Connect Oura Ring"
3. Authorize the application with your Oura account
4. You'll be redirected to the `/sleep` endpoint showing your sleep data in JSON format

## API Endpoints

- `GET /` - Home page with login link
- `GET /login` - Initiates OAuth flow
- `GET /callback` - OAuth callback handler
- `GET /sleep` - Displays sleep data (requires authentication)

## Security Notes

- The app uses a random secret key generated at runtime
- Never commit your `.env` file to version control
- In production, use a persistent secret key and HTTPS

## License

MIT
