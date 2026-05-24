# Dockerfile for DataVizChallengeV3
# Uses a slim Python image for a smaller, faster build

FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Install system dependencies required for some Python libraries
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy only the requirements first to leverage Docker caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project into the container
COPY . .

# Create a directory for cache files
RUN mkdir -p /app/cache

# Expose any relevant port (if you have a web server, adjust as needed)
EXPOSE 5000

# Command to run your main application menu
CMD ["python", "main.py"]
