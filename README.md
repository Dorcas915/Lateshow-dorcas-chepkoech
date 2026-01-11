# Late Show API

A Flask REST API for managing late show episodes, guests, and their appearances.

## Setup

1. Install dependencies:

pip install flask flask-sqlalchemy


2. Initialize database:

python seed.py


3. Run the application:

python app.py



## API Endpoints

### Episodes
- GET /episodes - Get all episodes
- POST /episodes - Create episode
- GET /episodes/<id> - Get episode by ID

### Guests
- GET /guests - Get all guests
- POST /guests - Create guest

### Appearances
- GET /appearances - Get all appearances
- POST /appearances - Create appearance

## Example Requests

### Create Episode

POST /episodes
{
  "date": "1/13/99",
  "number": 3
}


### Create Guest

POST /guests
{
  "name": "John Doe",
  "occupation": "Comedian"
}


### Create Appearance

POST /appearances
{
  "rating": 4,
  "guest_id": 1,
  "episode_id": 1
}


## Database Schema

- **Episodes**: id, date, number
- **Guests**: id, name, occupation
- **Appearances**: id, rating (1-5), episode_id, guest_id