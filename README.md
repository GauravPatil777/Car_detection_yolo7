# Car Detection API using YOLO11n

## About the Project

This project detects cars in uploaded images using the YOLO11n object detection model.

It provides a FastAPI backend and a simple web interface where users can upload an image, select a confidence threshold, and view detected cars with bounding boxes.

The detection results are also stored in MongoDB so users can view their previous scans.

## Features

- Detects cars in JPG and PNG images.
- Displays bounding boxes around detected cars.
- Allows users to change the confidence threshold.
- Returns car count, coordinates, confidence scores, and processing time.
- Saves detection history in MongoDB.
- Provides an API to view previous detection records.
- Includes a health-check endpoint.

## Technologies Used

- Python
- FastAPI
- Ultralytics YOLO11n
- MongoDB
- PyMongo
- Pillow
- HTML, CSS, and JavaScript

## Project Structure

```text
car_detection_api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── detector.py
│   └── db.py
│
├── static/
│   └── index.html
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.9 or above
- MongoDB installed and running locally, or a MongoDB Atlas account
- Internet connection for the initial model download

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_PUBLIC_REPOSITORY_URL
cd car_detection_api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MongoDB

Create a `.env` file in the project root directory.

Add the following connection string:

```env
MONGODB_URL=mongodb://localhost:27017
```

For MongoDB Atlas, use your own Atlas connection string instead.

The application uses the following database and collection:

- Database: `car_detection_db`
- Collection: `detection_history`

MongoDB creates the database and collection automatically when the first detection result is saved.

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

Once the server starts, open:

- Web Application: http://127.0.0.1:8000/
- API Documentation: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

## Dependencies

The project uses the following Python libraries:

| Library | Purpose |
|---|---|
| fastapi | Creates the REST API |
| uvicorn | Runs the FastAPI application |
| ultralytics | Loads and runs the YOLO model |
| pymongo | Connects Python with MongoDB |
| python-multipart | Handles image uploads |
| pillow | Opens and validates uploaded images |

## YOLO Model Details

This project uses **YOLO11n (Nano)** through the Ultralytics library.

Model file: `yolo11n.pt`

The model is loaded when the FastAPI application starts. If the model weights are not already available locally, Ultralytics automatically downloads them on the first run.

The model is loaded once during application startup and reused for subsequent image detection requests.

## Car Detection and Confidence Threshold

The YOLO model detects different objects in an uploaded image and assigns each detection a class ID and confidence score.

In the COCO dataset, the class ID for a car is `2`. The application keeps only detections with this class ID and ignores other objects.

The default confidence threshold is `0.35` (35%). Only predictions meeting the selected threshold are considered.

A lower threshold may detect more cars but can also produce false detections. A higher threshold gives stricter predictions but may miss some cars.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/detect-cars` | Upload an image and detect cars |
| GET | `/api/v1/history` | Get recent detection history |
| GET | `/health` | Check API status |

### Image Upload

The detection endpoint accepts JPEG and PNG images up to 5 MB.

It also supports a configurable confidence threshold:

```text
/api/v1/detect-cars?conf_threshold=0.35
```

Invalid file types, oversized files, and corrupted images return an error response.

## Screenshots

The following screenshots demonstrate the working application and its results.

### 1. Web Application – Car Detection Result

Add a screenshot showing:
- Uploaded car image
- Bounding boxes around detected cars
- Car count and detection result

![Web Application Result](screenshots/web-result.png)

### 2. Postman – Successful Response

Add a screenshot showing a successful image upload request and the JSON detection response.

![Postman Success](screenshots/postman-success.png)

### 3. MongoDB Compass – Detection History

Add a screenshot showing the `car_detection_db` database and `detection_history` collection with saved detection records.

![MongoDB Detection History](screenshots/mongodb-history.png)

## AI Assistance Disclosure

AI tools were used for assistance during development, including understanding concepts, debugging errors, and improving documentation.

Public links to the AI conversations used during this project:

1. [AI Conversation 1 – Add your public share link](https://chatgpt.com/share/6b192da3-7e48-83ec-b246-584a1828a6ee)


Replace these placeholders with the actual public ChatGPT conversation links before submitting.

## Conclusion

This project demonstrates how YOLO object detection can be integrated with FastAPI and MongoDB to build a simple car detection application.

It supports image uploads, car detection, bounding box visualization, confidence threshold selection, and detection history storage.