
FROM node:20-alpine AS frontend_build
WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend .
RUN npm run build

FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements.txt ./backend/requirements.txt
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend ./backend
COPY --from=frontend_build /frontend/dist ./backend/static
CMD ["bash","-lc","uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT"]
