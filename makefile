# Variables
IMAGE_TRAIN=digit-trainer:v1
IMAGE_API=digit-predictor:v1
CONTAINER_NAME=digit-api-container

# Default target: Run everything in order
all: stop train build run

# Train the model
train:
	@echo "--- Building Training Image ---"
	docker build -f dockerfile.train -t $(IMAGE_TRAIN) .
	@echo "--- Running Training Job ---"
	docker run --rm -v "$(PWD)/model":/app/model $(IMAGE_TRAIN)

# Build the API image
build:
	@echo "--- Building API Image ---"
	docker build -t $(IMAGE_API) .

# Run the API container
run:
	@echo "--- Starting API Container ---"
	docker run -d --name $(CONTAINER_NAME) -p 8000:8000 $(IMAGE_API)
	@echo "SUCCESS: API is running at http://localhost:8000/docs"

# Helper to stop and remove any existing container
stop:
	@echo "--- Stopping existing containers ---"
	-docker stop $(CONTAINER_NAME)
	-docker rm $(CONTAINER_NAME)

# Helper to view logs
logs:
	docker logs -f $(CONTAINER_NAME)