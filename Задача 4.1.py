READ = 1 << 0
WRITE = 1 << 1
DELETE = 1 << 2
ADMIN = 1 << 3

ROLES = {"READ": READ, "WRITE": WRITE, "DELETE": DELETE, "ADMIN": ADMIN}
ALL_RIGHTS = READ | WRITE | DELETE | ADMIN


def describe(permissions):
    names = [name for name, mask in ROLES.items() if permissions & mask]
    return f"{permissions:04b} -> {', '.join(names) if names else 'немає прав'}"


def has_right(permissions, mask):
    return permissions & mask == mask


def grant(permissions, mask):
    return permissions | mask


def revoke(permissions, mask):
    return permissions & ~mask


def toggle(permissions, mask):
    return permissions ^ mask


permissions = int(input("Введіть початкові права користувача (0-15): "))

if not 0 <= permissions <= ALL_RIGHTS:
    print("Помилка: значення має бути в межах від 0 до 15")
else:
    print(f"Початкові права:    {describe(permissions)}")
    print(f"Чи є право WRITE:   {has_right(permissions, WRITE)}")

    permissions = grant(permissions, WRITE)
    print(f"Після видачі WRITE: {describe(permissions)}")

    permissions = revoke(permissions, READ)
    print(f"Після зняття READ:  {describe(permissions)}")

    permissions = toggle(permissions, ADMIN)
    print(f"Після перемикання ADMIN: {describe(permissions)}")

    print(f"Чи є всі права:     {has_right(permissions, ALL_RIGHTS)}")