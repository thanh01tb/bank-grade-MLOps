FROM python:3.12-slim
WORKDIR /app

#1. Thứ ít thay đổi nhất, nên đặt lên đầu tiên để tận dụng cache của Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#2. Thứ hai thay đổi, nên đặt sau
COPY app.py . 

#3.Không nên dùng root user, tạo user mới để chạy ứng dụng(yêu cầu bảo mật)
RUN useradd --create-home appuser
USER appuser

EXPOSE 8080
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]