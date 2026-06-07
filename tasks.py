from celery import Celery
app = Celery(
    'TestApp',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379/0'
)

app.conf.update(
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    timezone='UTC',
    enable_utc=True,
)

@app.task
def add(x, y):
    return x + y

@app.task
def mock_process_data(data):
    import time
    time.sleep(5)
    return f"Processed: {data.upper()}"