FROM python:3.12-slim
WORKDIR /app
COPY reqirement.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python","app.py"]