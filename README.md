# Setup virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

# Install requirements

```bash
pip install -r requirements.txt
pip install -e .
```

# Setup the model
python3 -m src.train

## Running API endpoint

```bash
uvicorn main:app --reload
```

## Make files

```bash
make all
```

## Build and run docker

Open docker in the background and run

```bash
docker build -t digit-predictor:v1 .
```

```bash
docker run -p 8000:8000 digit-predictor:v1
```



## FastAPI Response

### API Docs

http://127.0.0.1:8000/docs

![API Docs](assets/docs.png)

### Sample Image - Digit 0

![Sample Image](assets/digit0.png)

### API Response to predict digit

![API Response](assets/api_response_predict_0.png)

### API Response to fetch accuracy

![API Response](assets/api_response_accuracy.png)