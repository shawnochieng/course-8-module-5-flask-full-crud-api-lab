# Event Management RESTful API

A simple backend RESTful API built with Python and Flask to handle event scheduling data. This application implements full CRUD operations, using in-memory mock data stores to handle data persistence securely.

---

## Technical Features Implemented
* **Robust Input Validation**: Verifies JSON headers and checks for empty payloads (`400 Bad Request`).
* **Clean Error Handling**: Catches missing indices cleanly and serves localized feedback objects (`404 Not Found`).
* **Strict HTTP Status Codes**: Explicitly serves `201`, `200`, `204`, `400`, and `404` where contextually appropriate.

---

## API Endpoint Reference

### 1. Welcome Diagnostics
* **Route**: `GET /`
* **Description**: Confirms the operational state of the web application server.
* **Response Sample (`200 OK`)**:
```json
{
  "message": "Welcome to the Event Management API"
}
```

### 2. Fetch All Event Records
* **Route**: `GET /events`
* **Description**: Returns a structured list arrays indexing every current entry.
* **Response Sample (`200 OK`)**:
```json
[
  { "id": 1, "title": "Tech Meetup" },
  { "id": 2, "title": "Python Workshop" }
 ]
```

### 3. Register New Event
* **Route**: `POST /events`
* **Headers**: `Content-Type: application/json`
* **Payload Parameter**: `{"title": "String"}`
* **Response Sample (`201 Created`)**:
```json
{
  "id": 3,
  "title": "Hackathon"
}
```

### 4. Modify Event Record Title
* **Route**: `PATCH /events/<id>`
* **Headers**: `Content-Type: application/json`
* **Payload Parameter**: `{"title": "String"}`
* **Response Sample (`200 OK`)**:
```json
{
  "id": 1,
  "title": "Hackathon 2025"
}
```

### 5. Remove Target Event
* **Route**: `DELETE /events/<id>`
* **Description**: Purges the identified item cleanly from memory arrays.
* **Response Sample (`204 No Content`)**: *(Returns an empty response body)*.

---

## Error Handling Specifications


| Status Code | Reason for Trigger | Error JSON Payload Example |
| :--- | :--- | :--- |
| **`400 Bad Request`** | Input validation failed due to a missing `"title"` field. | `{"error": "Bad Request: 'title' field is required."}` |
| **`404 Not Found`** | The requested resource `id` does not exist in the collection. | `{"error": "Resource Not Found: Event with ID 99 does not exist."}` |

