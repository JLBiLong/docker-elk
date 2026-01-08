# ml_service/Dockerfile
#FROM python:3.8-slim

#WORKDIR /app
## Copy file app.py từ thư mục hiện tại (ml_service) vào /app trong container
#COPY app.py /app/

#RUN pip install flask

#EXPOSE 5000

#CMD ["python", "app.py"]


FROM python:3.10-slim
WORKDIR /app
COPY app.py .
RUN pip install flask
CMD ["python", "app.py"]
