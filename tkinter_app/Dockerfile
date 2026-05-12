# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Install system dependencies required for Tkinter and SQLite
RUN apt-get update && apt-get install -y \
    python3-tk \
    sqlite3 \
    libx11-6 \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Environment variable to ensure output is not buffered
ENV PYTHONUNBUFFERED=1

# Run the application using Python module execution
CMD ["python", "-m", "app.main"]
