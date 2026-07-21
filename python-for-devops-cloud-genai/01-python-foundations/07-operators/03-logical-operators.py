# AND
age = 22
has_voter_id = True

is_eligible_to_vote = (age >= 18) and has_voter_id

print(f"Age                     : {age}")
print(f"Has Voter ID            : {has_voter_id}")
print(f"Eligible to Vote?       : {is_eligible_to_vote}")

age = 16
is_eligible_to_vote = (age >= 18) and has_voter_id

print(f"\nAge                     : {age}")
print(f"Has Voter ID            : {has_voter_id}")
print(f"Eligible to Vote?       : {is_eligible_to_vote}")

# OR
has_upi = False
has_cash = True
has_card = False

can_pay = has_upi or has_cash or has_card

print(f"\nHas UPI                 : {has_upi}")
print(f"Has Cash                : {has_cash}")
print(f"Has Card                : {has_card}")
print(f"Can Pay?                : {can_pay}")

# False only when ALL conditions are false
has_upi = False
has_cash = False
has_card = False

can_pay = has_upi or has_cash or has_card

print(f"\nHas UPI                 : {has_upi}")
print(f"Has Cash                : {has_cash}")
print(f"Has Card                : {has_card}")
print(f"Can Pay?                : {can_pay}")

# NOT
is_server_down = False

print(f"\nIs Server Down?         : {is_server_down}")
print(f"NOT is_server_down      : {not is_server_down}")

is_verified = True

print(f"\nIs Verified?            : {is_verified}")
print(f"NOT is_verified         : {not is_verified}")