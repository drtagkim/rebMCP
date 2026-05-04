FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=8080
# ENV REB_API_KEY is omitted for security; should be provided via Cloud Run settings
EXPOSE 8080
CMD ["python", "server.py"]
