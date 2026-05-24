from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# Helper function to find an event by ID
def find_event(event_id):
    for event in events:
        if event.id == event_id:
            return event
    return None


# 1. GET / - Welcome route
@app.route("/", methods=["GET"])
def welcome():
    return jsonify({"message": "Welcome to the Event Management API"}), 200


# 2. GET /events - Retrieve all events 
@app.route("/events", methods=["GET"])
def get_events():
    return jsonify([event.to_dict() for event in events]), 200


# 3. POST /events - Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json()
    
    # Input validation: check if 'title' exists and is not empty
    if not data or "title" not in data:
        return jsonify({"error": "Bad Request: 'title' field is required."}), 400
        
    # Generate an incremental ID based on the last item
    new_id = events[-1].id + 1 if events else 1
    new_event = Event(id=new_id, title=data["title"])
    events.append(new_event)
    
    # Return 201 Created status code with the newly created resource
    return jsonify(new_event.to_dict()), 201


# 4. PATCH - Update the title of an event
@app.route("/events/<int:id>", methods=["PATCH"])
def update_event(id):
    event = find_event(id)
    if not event:
        return jsonify({"error": f"Resource Not Found: Event with ID {id} does not exist."}), 404
        
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Bad Request: 'title' field is required to update."}), 400
        
    event.title = data["title"]
    
    return jsonify(event.to_dict()), 200


# 5. DELETE - Remove an event from the list
@app.route("/events/<int:id>", methods=["DELETE"])
def delete_event(id):
    event = find_event(id)
    if not event:
        return jsonify({"error": f"Resource Not Found: Event with ID {id} does not exist."}), 404
        
    events.remove(event)
    
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
