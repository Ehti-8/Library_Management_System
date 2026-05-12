# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the web application code
COPY . .

# Make port 5000 available to the world outside this container
EXPOSE 5000

# Environment variable to ensure output is not buffered
ENV PYTHONUNBUFFERED=1

# Run the Flask application
CMD ["python", "app.py"]
