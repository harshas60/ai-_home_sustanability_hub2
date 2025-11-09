# -----------------------------
# Base Image
# -----------------------------
FROM python:3.11-slim

# -----------------------------
# Set Workdir
# -----------------------------
WORKDIR /app

# -----------------------------
# Copy Project Files
# -----------------------------
COPY ./backend /app/backend
COPY ./data /app/data
COPY ./models /app/models
COPY requirements.txt /app/

# -----------------------------
# Install Dependencies
# -----------------------------
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# -----------------------------
# Set Environment Variables
# -----------------------------
ENV FLASK_APP=backend.app
ENV FLASK_ENV=development
ENV PYTHONUNBUFFERED=1

# -----------------------------
# Expose Port
# -----------------------------
EXPOSE 5000

# -----------------------------
# Run Flask App
# -----------------------------
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
