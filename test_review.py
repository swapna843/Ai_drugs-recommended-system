from app import app

with app.test_client() as client:
    response = client.get('/review')
    print(f'Status Code: {response.status_code}')
    if response.status_code != 200:
        print(f'Error: {response.status_code}')
    else:
        print('Route works successfully!')
