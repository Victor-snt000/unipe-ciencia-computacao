# Question 4
# A programming student was hired to create a system that classifies wind speed
# according to the Beaufort scale (simplified version). They delivered the code
# below, but the system is returning wrong results for some wind values. The
# supervisor noticed the problem and asked you to identify and fix it.
#
#   speed = 45
#
#   if speed < 20:
#       print("Weak wind")
#   if speed < 50:
#       print("Moderate wind")
#   if speed >= 50:
#       print("Strong wind")
#
# Identify the logic error in the code above, briefly explain why it is wrong,
# and rewrite it correctly using if, elif and else. For speed = 45, the output
# must be only one line.
# Expected output: Moderate wind
#
# ERROR: the three blocks are independent ifs, so all of them are evaluated.
# With speed < 20 (e.g. 10), both "Weak wind" and "Moderate wind" are printed,
# since 10 is also < 50. The tests should be mutually exclusive, which is
# guaranteed by chaining with elif/else: as soon as one condition is true, the
# others are skipped.

speed = 45

if speed < 20:
    print("Weak wind")
elif speed < 50:
    print("Moderate wind")
else:
    print("Strong wind")
