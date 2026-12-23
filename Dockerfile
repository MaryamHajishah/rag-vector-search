FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 PYTHONPATH=/app/src
WORKDIR /app
# Exact versions from requirements.lock. The CPU build of torch exists only on PyTorch's own index, so it comes first; the
# second command finds it installed and takes everything else from PyPI.
COPY requirements.lock .
RUN pip install --no-deps "$(grep ^torch== requirements.lock)" --index-url https://download.pytorch.org/whl/cpu
RUN pip install -r requirements.lock
# Non-root user. Model weights are not baked in: the Hugging Face cache is a volume mounted at
# /home/app/.cache/huggingface (created here so the volume is owned by this user). logs/ holds queries.jsonl.
RUN useradd --create-home --uid 1000 app && mkdir -p /home/app/.cache/huggingface /app/logs \
    && chown -R app /home/app/.cache /app/logs
COPY src/ src/
USER app
EXPOSE 8000
CMD ["uvicorn", "rvs.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
