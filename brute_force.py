from utils import success, error

def brute_force(target_password, wordlist_file):
    print("\nStarting Brute Force...\n")

    with open(wordlist_file, "r") as file:
        for password in file:
            password = password.strip()
            print(f"Trying: {password}")

            if password == target_password:
                success(f"Password Found: {password}")
                return password

    error("Password not found")
    return None

