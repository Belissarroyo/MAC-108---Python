# Identify the attack Signatures - nested data structure

#Can use HTML/CSS to format user interface for better visualization of the data structure (ExtraCredit)

siem_logs = {
    'member_1': {'username': 'Belissa', 'status': 'active', 'failed_attempts': 1},
    'member_2': {'username': 'Juani', 'status': 'locked', 'failed_attempts': 15},
    'member_3': {'username': 'Skyler', 'status': 'active', 'failed_attempts': 0},
    'member_4': {'username': 'Elvis', 'status': 'active', }
    # In case of missing key/data, use .get() to avoid KeyError/Program crash

}


# Task 1: Account Locker - flag brute-force targets (> 5 failed attempts)

for user_id, data in siem_logs.items():
    failed_attempts = data.get('failed_attempts', 0)  
    # .get() Prevents crash- no KeyError for user_004 with no failed_attempts key. Default to 0 if key is missing.
    if failed_attempts > 5:
        data['status'] = 'locked'
        username = data['username']
        print(f"Alert: Account locked for user: {username} for rest of the day due to {failed_attempts} failed login attempts.")


# Task 2: Enable 2FA for all users - add .value to each user's dictionary
for data in siem_logs.values():
    data['2FA_enabled'] = True

# Task 3: Generate an audit report for all users - easy to read format for SOC Analyst to review

for user_id, data in siem_logs.items():
    username = data.get('username', 'Unidentified User')
    status = data.get('status', 'N/A')
    mfa_enabled = data.get('2FA_enabled', 'N/A')
    attempts = data.get('failed_attempts', 0)
    print(f"Audit Report - User: {username},\nStatus: {status},\nMFA Enabled: {mfa_enabled}, \nFailed Attempts: {attempts}\n")

