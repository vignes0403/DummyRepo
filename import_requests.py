import requests

def test_api():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url)

        print("Status Code:", response.status_code)

        if response.status_code == 200:
            data = response.json()
            print("Title:", data["title"])
            print("✅ Test Passed")
        else:
            print("❌ Test Failed")

    except Exception as e:
        print("Error occurred:", e)

if __name__ == "__main__":
    test_api()