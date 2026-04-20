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


    import requests
import time

def check_site_health(url):
    """Pings a website and reports its status and response time."""
    print(f"🩺 Checking vitals for: {url}")
    
    # Start the stopwatch
    start_time = time.time()
    
    try:
        # Attempt to grab the page (with a 5-second patience limit)
        response = requests.get(url, timeout=5)
        
        # Stop the stopwatch and convert to milliseconds
        response_time = round((time.time() - start_time) * 1000, 2)
        
        if response.status_code == 200:
            print(f"✅ STATUS: Healthy (200 OK)")
            print(f"⏱️ SPEED : {response_time} ms")
        else:
            print(f"⚠️ STATUS: Sick (HTTP Code {response.status_code})")
            
    except requests.exceptions.RequestException as e:
        # If the server is completely down or the internet is out
        print(f"💀 STATUS: Dead on arrival.")
        print(f"🔍 Error : {e}")

# ==========================================
# 🚀 EXECUTION
# ==========================================
if __name__ == "__main__":
    # Swap this with any API endpoint or website you want to test
    target_url = "https://www.github.com"
    check_site_health(target_url)