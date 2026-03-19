# Dockerfile - Instructions to build the container image

# Step 1: Start from an official Python image
# 'slim' is a smaller version without unnecessary tools
FROM python:3.11-slim

# Step 2: Set where we work inside the container
WORKDIR /app

# Step 3: Copy requirements FIRST
# Docker caches layers - if requirements.txt hasn't changed,
# Docker skips the pip install step next time (faster builds)
COPY requirements.txt .

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy all application files into the container
COPY . .

# Step 6: Tell Docker this container listens on port 5000
EXPOSE 5000

# Step 7: Run the app using gunicorn (production-grade server)
# -w 2=2 worker processes
# -b 0.0.0.0:5000 = listen on all interfaces, port 5000
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]