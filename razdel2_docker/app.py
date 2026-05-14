import requests


URLS = [
    "https://tools-httpstatus.pickup-services.com/100",
    "https://tools-httpstatus.pickup-services.com/200",
    "https://tools-httpstatus.pickup-services.com/301",
    "https://tools-httpstatus.pickup-services.com/404",
    "https://tools-httpstatus.pickup-services.com/500",
]


def send_request(url):
    response = requests.get(url, timeout=10, allow_redirects=False)
    status_code = response.status_code

    if 100 <= status_code < 400:
        print("Request:", url)
        print("Status code:", status_code)
        print("Response body:", response.text)
        print("-" * 40)
    else:
        raise Exception(f"Error status code: {status_code}, body: {response.text}")

def main():
    for url in URLS:
        try:
            send_request(url)
        except Exception as error:
            print("Request:", url)
            print("Exception:", error)
            print("-" * 40)


if __name__ == "__main__":
    main()

