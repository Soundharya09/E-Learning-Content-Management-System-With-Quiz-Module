import urllib.request

def test_url(url):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                print(f"SUCCESS: {url} returned 200")
            else:
                print(f"FAILED: {url} returned {response.status}")
    except Exception as e:
        print(f"FAILED: {url} Error - {e}")

if __name__ == '__main__':
    from threading import Thread
    from app import create_app
    app = create_app()
    def run_app():
        app.run(port=5000, use_reloader=False)
    
    t = Thread(target=run_app)
    t.daemon = True
    t.start()
    
    import time
    time.sleep(2)
    
    test_url("http://127.0.0.1:5000/")
    test_url("http://127.0.0.1:5000/auth/login")
    test_url("http://127.0.0.1:5000/auth/register")
    test_url("http://127.0.0.1:5000/auth/forgot-password")
