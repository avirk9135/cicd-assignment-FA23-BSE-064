# Test agent image: Python + Selenium + pytest + Chromium + ChromeDriver
FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir selenium pytest

ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER_PATH=/usr/bin/chromedriver \
    SITE_URL=http://web

WORKDIR /tests
COPY test_site.py .

# Test reports and screenshots are written here (mount a volume to keep them)
RUN mkdir -p /tests/reports
CMD ["pytest", "-v", "test_site.py", "--junitxml=reports/results.xml"]
