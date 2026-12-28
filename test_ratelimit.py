from server_login import check_rate_limit, rate_limit_data

TEST_IP = '192.168.1.100'

rate_limit_data.pop(TEST_IP, None)

for attempt in range(1, 5):
    result = check_rate_limit(TEST_IP)
    print(f'Attempt {attempt}: {result}')