FROM python:3.13-slim
WORKDIR /lab
COPY agent.py test_agent.py solution.py ./
RUN python -m unittest && python solution.py
USER 10001
ENTRYPOINT ["python","agent.py"]
