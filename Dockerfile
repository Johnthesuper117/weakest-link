# 1. Use an official Python runtime as a parent image
# 'slim' is a smaller, lighter version of Python
FROM python:3.9-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the current directory contents into the container at /app
COPY . /app

# 4. Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 5. Make port 5000 available to the world outside this container
EXPOSE 5000

# 6. Run app.py when the container launches
CMD ["python", "app.py"]