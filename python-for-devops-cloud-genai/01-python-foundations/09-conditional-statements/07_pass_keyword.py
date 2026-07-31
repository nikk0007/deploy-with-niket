# The pass Keyword

exam_scheduled = True

# WRONG - this would raise: IndentationError: expected an indented block
# if exam_scheduled:
# else:
#     print("Centre is closed.")

# RIGHT - use pass as a placeholder
if exam_scheduled:
    pass  # will fill in the real logic later
else:
    print("Centre is closed.")

print("Program continued without errors.")

