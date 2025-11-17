FROM public.ecr.aws/lambda/python:3.12

# Install dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt --target "${LAMBDA_TASK_ROOT}"

# Copy Lambda handler
COPY app.py ${LAMBDA_TASK_ROOT}

CMD ["app.handler"]
