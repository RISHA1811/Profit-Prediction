# Base image
FROM python:3.9-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency file first (better caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files
COPY . .

# Cloud platforms use PORT env variable
ENV PORT=8000

# Expose port
EXPOSE 8000

# Start the app
CMD ["python", "application.py"]
