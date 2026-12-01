FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY final_mvp/requirements.txt /app/requirements.txt
RUN python -m pip install -r requirements.txt
COPY final_mvp/ /app/final_mvp/
COPY tests/test_final_mvp.py tests/test_factor_teaching.py /app/tests/
RUN python final_mvp/experiment.py --self-test && python -m unittest discover -s tests -v
EXPOSE 8501
CMD ["python", "-m", "streamlit", "run", "final_mvp/app.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true", "--browser.gatherUsageStats=false"]
