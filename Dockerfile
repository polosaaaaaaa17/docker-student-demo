FROM python:3.12-slim
WORKDIR /app
COPY app.py .
ENV APP_NAME=student-demo
ENV PORT=8080
ENV LOG_DIR=/app/logs
EXPOSE 8080
CMD ["python", "app.py"]