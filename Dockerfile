FROM python:3.11-slim
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port the app will listen on
ENV PORT=8000
EXPOSE 8000

CMD sh -c "gunicorn run:app --bind 0.0.0.0:$PORT"