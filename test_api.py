import requests
import json

BASE_URL = 'http://127.0.0.1:8000'

def test_api():
    try:
        # 1. Login to get token
        print("\n--- Step 1: Login ---")
        login_data = {'username': 'admin', 'password': 'admin123'}
        r = requests.post(f'{BASE_URL}/api/auth/login/', json=login_data)
        if r.status_code == 200:
            token = r.json().get('token')
            print(f"Login Successful! Token: {token}")
        else:
            print(f"Login Failed ({r.status_code}): {r.text}")
            return

        # 2. Create a Trainee
        print("\n--- Step 2: Create Trainee (Protected) ---")
        headers = {'Authorization': f'Token {token}'}
        trainee_data = {
            'first_name': 'Ali',
            'last_name': 'Hassan',
            'email': 'ali@example.com'
        }
        r = requests.post(f'{BASE_URL}/api/trainees/', json=trainee_data, headers=headers)
        print(f"Create Status: {r.status_code}")
        try:
            print(f"Create Response: {r.json()}")
        except:
            print(f"Create Response (Text): {r.text}")

        # 3. List all Trainees (Public)
        print("\n--- Step 3: List Trainees (Public) ---")
        r = requests.get(f'{BASE_URL}/api/trainees/')
        print(f"List Status: {r.status_code}")
        try:
            print(f"Data: {json.dumps(r.json(), indent=2)}")
        except:
            print(f"Data (Text): {r.text}")
    except Exception as e:
        print(f"Script Error: {e}")

if __name__ == '__main__':
    test_api()
