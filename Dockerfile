# Start from a slim Python image
FROM python:3.10-slim

# Create a working directory
WORKDIR /app

# Copy project files into the container
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 5000
EXPOSE 5000

# Run the app
CMD ["python3", "EmpApp.py"]
