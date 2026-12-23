password = "Mca@2026"

uppercase = False
lowercase = False
digit = False
special = False
space = False

if len(password) >= 8:
    length = True
else:
    length = False

for ch in password:

    if ch.isupper():
        uppercase = True

    elif ch.islower():
        lowercase = True

    elif ch.isdigit():
        digit = True

    elif ch.isspace():
        space = True

    else:
        special = True

missing = []

if not length:
    missing.append("Minimum 8 characters required")

if not uppercase:
    missing.append("At least one uppercase letter required")

if not lowercase:
    missing.append("At least one lowercase letter required")

if not digit:
    missing.append("At least one digit required")

if not special:
    missing.append("At least one special character required")

if space:
    missing.append("Password should not contain spaces")

if len(missing) == 0:
    print("Password Strength: Strong")
else:
    print("Password Strength: Weak")
    print("Missing Conditions:")
    for condition in missing:
        print("-", condition)