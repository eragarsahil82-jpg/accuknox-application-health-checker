import requests
import time
import logging

# Configuration
TIMEOUT = 5
LOG_FILE = "health_check.log"

# Logging configuration
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def check_application(url):
    print(f"\nChecking application: {url}")

    start_time = time.time()

    try:
        response = requests.get(url, timeout=TIMEOUT)
        response_time = (time.time() - start_time) * 1000

        if 200 <= response.status_code < 300:
            status = "HEALTHY"
            log_level = logging.info
        else:
            status = "UNHEALTHY"
            log_level = logging.error

        message = (
            f"{url} | Status: {status} | "
            f"HTTP Code: {response.status_code} | "
            f"Response Time: {response_time:.2f} ms"
        )

        print(message)
        log_level(message)

    except requests.exceptions.Timeout:
        message = f"{url} | UNHEALTHY | Request timed out"
        print(message)
        logging.error(message)

    except requests.exceptions.ConnectionError:
        message = f"{url} | UNHEALTHY | Connection failed"
        print(message)
        logging.error(message)

    except requests.exceptions.RequestException as error:
        message = f"{url} | UNHEALTHY | Error: {error}"
        print(message)
        logging.error(message)


if __name__ == "__main__":
    application_url = input("Enter application URL: ").strip()

    if not application_url.startswith(("http://", "https://")):
        application_url = "https://" + application_url

    check_application(application_url)
