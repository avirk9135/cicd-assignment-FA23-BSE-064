# cicd-assignment-FA23-BSE-064

Cloud Computing Lab Assignment 3 (CI/CD pipeline) by Muhammad Asim Virk, FA23-BSE-064.

| Path | What it is |
|---|---|
| `index.html` | The web page: name, roll number, a button that shows a message, a text box with Submit |
| `Dockerfile` | Serves the page with nginx |
| `tests/Dockerfile` | Selenium test agent: Python, Selenium, pytest, Chromium, ChromeDriver |
| `tests/test_site.py` | Selenium tests (title, heading, button click, text box input, empty input) |

## Run the tests by hand

```bash
docker network create cicd-net
docker build -t cicd-web .
docker run -d --name web --network cicd-net -p 8081:80 cicd-web
docker build -t cicd-test-agent tests
docker run --rm --network cicd-net -v "$PWD/reports:/tests/reports" cicd-test-agent
```

Results go to `reports/results.xml` (JUnit) and a screenshot to `reports/text_submit.png`.
