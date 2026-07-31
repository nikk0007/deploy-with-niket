# NESTED IF

# Syntax reminder:
#
# if outer_condition:
#     if inner_condition:
#         ...   # both True
#     else:
#         ...   # outer True, inner False
# else:
#     ...       # outer itself was False
#
# Indentation tells Python which "else" belongs to which "if".


# Mini Project: Exam Hall Entry System
#
# Student is allowed in ONLY if:
#   - exam is scheduled today, AND
#   - biometric is verified
#
# The inner check only happens if the outer check passes.

exam_scheduled = True
biometric_verified = False

# dont use AND condition here
if exam_scheduled:
    if biometric_verified:
        print("Entry granted. Proceed to your hall.")
    else:
        print("Biometric failed. Report to the help desk.")
else:
    print("No exam scheduled today. Centre is closed.")


