from database import login

existing_user = login('mmmm', 'WrongTestPassword123')
missing_user = login('user_does_not_exist', 'WrongTestPassword123')
locked_user = login('lock', 'WrongTestPassword123')

print('Existing user:', existing_user)
print('Missing user:', missing_user)
print('Locked user:', locked_user)