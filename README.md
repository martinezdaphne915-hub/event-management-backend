# Daphne: Event Management Service

## 1. Project Overview

Daphne: Event Management Service is a Django REST Framework backend application that allows authenticated organizers to manage events.

The application provides REST API endpoints for creating, listing, retrieving, updating, deleting and cancelling events.

It also supports event image uploads, category and location filtering, and event validation.

## 2. Features

- Create events.
- List all events.
- Retrieve event details.
- Update existing events.
- Delete events.
- Cancel events.
- Upload event images.
- Filter events by category and location.
- Search events by title, description and location.
- Sort events by selected fields.
- Validate event dates and capacity.
- Restrict event modifications to authorized organizers.

## 3. Technologies Used

- Python 3
- Django
- Django REST Framework
- SQLite
- django-filter
- Pillow
- Git and GitHub

## 4. Event Fields

Each event contains:

| Field | Description |
|---|---|
| title | Event title |
| description | Event description |
| image | Uploaded event image |
| location | Event location |
| category | Event category |
| start_date | Event starting date and time |
| end_date | Event ending date and time |
| capacity | Maximum number of participants |
| status | Event status |
| organizer | User responsible for the event |

Available event statuses:

- draft
- published
- cancelled
- completed

## 5. Installation and Setup

### Clone the repository

```bash
git clone https://github.com/martinezdaphne915-hub/event-management-backend.git
cd event-management-backend
```

### Create a virtual environment

```bash
python3 -m venv venv
```

### Activate the virtual environment

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Apply database migrations

```bash
python manage.py migrate
```

### Create an administrator account

```bash
python manage.py createsuperuser
```

### Start the development server

```bash
python manage.py runserver
```

The application will be available at:

http://127.0.0.1:8000/

## 6. API Endpoints

Base URL:

`http://127.0.0.1:8000/api/events/`

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/events/` | List events |
| POST | `/api/events/` | Create an event |
| GET | `/api/events/<id>/` | Retrieve an event |
| PUT | `/api/events/<id>/` | Update an event |
| PATCH | `/api/events/<id>/` | Partially update an event |
| DELETE | `/api/events/<id>/` | Delete an event |
| POST | `/api/events/<id>/cancel/` | Cancel an event |

Creating an event requires authentication. Event modifications and cancellation are restricted by organizer permissions.

## 7. Example: Create an Event

Endpoint:

`POST /api/events/`

Example JSON request:

```json
{
    "title": "Python Programming Workshop",
    "description": "A practical Python training session.",
    "location": "Douala, Cameroon",
    "category": "Technology",
    "start_date": "2027-02-10T10:00:00+01:00",
    "end_date": "2027-02-10T16:00:00+01:00",
    "capacity": 50,
    "status": "published"
}
```

The organizer is automatically assigned from the authenticated user.

## 8. Search and Filtering

### Filter by category

```text
/api/events/?category=Technology
```

### Filter by location

```text
/api/events/?location=Douala, Cameroon
```

### Search events

```text
/api/events/?search=Python
```

### Sort events

```text
/api/events/?ordering=start_date
```

Use `-` before a field to sort in descending order.

Example:

```text
/api/events/?ordering=-created_at
```

## 9. Event Image Uploads

The application currently uses local media storage.

Uploaded images are stored in:

```text
media/events/
```

Media configuration:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

The API supports multipart form data for image uploads.

AWS S3 integration can be added later if cloud storage is required.

## 10. Running Unit Tests

Run the event application tests using:

```bash
python manage.py test events
```

The current test suite covers:

- Listing events.
- Retrieving events.
- Creating events.
- Updating events.
- Deleting events.
- Filtering by category.
- Filtering by location.
- Cancelling events.
- Preventing repeated cancellation.

All nine tests currently pass.

## 11. Database

The project currently uses SQLite for development.

Database configuration is defined in:

```text
config/settings.py
```

## 12. Development Notes

This project is configured for local development.

Before production deployment:

- Set `DEBUG = False`.
- Configure a secure environment-based `SECRET_KEY`.
- Configure appropriate `ALLOWED_HOSTS`.
- Use production-ready media storage.
- Configure a production database and secure deployment settings.

## 13. GitHub Repository

Repository:

https://github.com/martinezdaphne915-hub/event-management-backend

Development branch:

`daphne`
