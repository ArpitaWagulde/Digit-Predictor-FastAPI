# Digit Predictor API (MLOps Docker Lab)

This project demonstrates a complete MLOps workflow for a machine learning application. It serves a Random Forest model via FastAPI to predict handwritten digits (MNIST dataset).

The project features a containerized pipeline that separates model training from model serving, orchestrated via a Makefile.

## Features

- **FastAPI for high-performance model serving**
- **Dockerized Training**: The model is trained inside a disposable Docker container to ensure reproducibility
- **Dockerized Serving**: The API runs in a lightweight, production-ready container
- **Automation**: A Makefile orchestrates the entire lifecycle (Stop → Train → Build → Run)
- **Volume Mapping**: Automatically saves trained artifacts (.pkl and metrics) from the container back to the host machine

## Project Structure

```
├── assets/               # Sample images for testing
├── model/                # Stores trained .pkl models and metrics.json
├── src/                  # Source code
├── dockerfile            # Multi-stage config or Serving config
├── dockerfile.train      # Config specifically for the Trainer
├── makefile              # Automation script (Mac/Linux)
├── requirements.txt      # Python dependencies
└── setup.py              # Package setup for import resolution
```

## Prerequisites

- Docker Desktop installed and running
- Make (Pre-installed on macOS/Linux. Windows users can use Git Bash or WSL)

## Quick Start (Mac / Linux / WSL)

The easiest way to run the project is using the included Makefile. This single command will stop old containers, train a fresh model, build the API image, and start the server.

Open your terminal and run:

```bash
make all
```

### What happens behind the scenes?

- **`make train`**: Builds digit-trainer:v1, runs it, and saves digit_model.pkl and metrics.json to your local model/ folder via a Docker volume
- **`make build`**: Builds digit-predictor:v1, copying the newly trained model inside
- **`make run`**: Starts the API container on port 8000

## Manual Instructions (Windows / No Make)

If you are on standard Windows Command Prompt or prefer running Docker commands manually:

### 1. Train the Model

This step runs the training script inside a container and saves the model to your local machine.

```bash
# Build the training image
docker build -f Dockerfile.train -t digit-trainer:v1 .

# Run training (maps local model folder to container)
# Windows (Command Prompt):
docker run --rm -v "%cd%/model":/app/model digit-trainer:v1

# Windows (PowerShell):
docker run --rm -v ${PWD}/model:/app/model digit-trainer:v1

# Mac/Linux:
docker run --rm -v "$(pwd)/model":/app/model digit-trainer:v1
```

### 2. Build and Run API

```bash
# Build the serving image
docker build -t digit-predictor:v1 .

# Run the container
docker run -d --name digit-api-container -p 8000:8000 digit-predictor:v1
```

## Stopping the Application

To stop and remove the running container:

### Using Make:

```bash
make stop
```

### Manual:

```bash
docker stop digit-api-container
docker rm digit-api-container
```

## API Endpoints

Once running, access the interactive documentation at: [http://localhost:8000/docs](http://localhost:8000/docs)

### POST /predict

Upload an image of a handwritten digit to get a prediction.

- **Input**: Image file
- **Output**: JSON with predicted digit

### GET /accuracy

Returns the accuracy of the trained model (calculated on the test set).

- **Output**: JSON with the accuracy score (0.0 - 1.0)

### GET /

Health check endpoint