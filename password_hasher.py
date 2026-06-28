"""
password_hasher.py
------------------
Secure Password Hashing & Verification Demo
Week 1 – Task 2 | Cybersecurity Internship

Demonstrates:
- Secure password hashing using bcrypt with automatic salting
- Password verification against stored hash
- Why bcrypt is preferred over MD5/SHA for password storage
- Visual comparison of weak vs strong hashing

Author: Harshit
Date: June 2025
"""

import bcrypt
import hashlib
import time
import getpass


# ─────────────────────────────────────────────
# SECTION 1: Utility Functions
# ─────────────────────────────────────────────

def hash_password(plain_password: str, rounds: int = 12) -> bytes:
    """
    Hash a password securely using bcrypt.

    bcrypt automatically:
    - Generates a unique random salt
    - Embeds the salt in the resulting hash
    - Applies the cost factor (rounds) to slow down brute force

    Args:
        plain_password: The user's plaintext password
        rounds: Work factor (cost). Higher = slower = more secure.
                12 is recommended for most systems (2024 standard).

    Returns:
        A bcrypt hash as bytes (includes salt + cost factor)
    """
    password_bytes = plain_password.encode('utf-8')
    salt = bcrypt.gensalt(rounds=rounds)
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed


def verify_password(plain_password: str, stored_hash: bytes) -> bool:
    """
    Verify a plaintext password against a stored bcrypt hash.

    bcrypt.checkpw extracts the salt from the stored hash
    and re-hashes the input — no need to store salt separately.

    Args:
        plain_password: Password entered by user at login
        stored_hash: The bcrypt hash stored in the database

    Returns:
        True if password matches, False otherwise
    """
    password_bytes = plain_password.encode('utf-8')
    return bcrypt.checkpw(password_bytes, stored_hash)


# ─────────────────────────────────────────────
# SECTION 2: Educational Comparison
# ─────────────────────────────────────────────

def compare_hashing_methods(password: str):
    """
    Compare bcrypt vs MD5 vs SHA-256 to show WHY bcrypt is better.
    Demonstrates: speed difference, uniqueness (salt), output format.
    """
    print("\n" + "=" * 60)
    print("  HASHING ALGORITHM COMPARISON")
    print("=" * 60)

    # MD5 (INSECURE – shown for educational comparison only)
    start = time.time()
    md5_hash = hashlib.md5(password.encode()).hexdigest()
    md5_time = (time.time() - start) * 1000
    print(f"\n❌ MD5 (INSECURE):")
    print(f"   Hash   : {md5_hash}")
    print(f"   Time   : {md5_time:.4f} ms")
    print(f"   Salt   : None (same input ALWAYS gives same output)")
    print(f"   Problem: Too fast — billions of hashes/sec possible")

    # SHA-256 (INSECURE for passwords – shown for educational comparison)
    start = time.time()
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()
    sha256_time = (time.time() - start) * 1000
    print(f"\n⚠️  SHA-256 (NOT for passwords):")
    print(f"   Hash   : {sha256_hash}")
    print(f"   Time   : {sha256_time:.4f} ms")
    print(f"   Salt   : None (still deterministic)")
    print(f"   Problem: Designed for speed — bad for password storage")

    # bcrypt (SECURE)
    print(f"\n✅ bcrypt (RECOMMENDED):")
    start = time.time()
    hash1 = hash_password(password, rounds=12)
    bcrypt_time1 = (time.time() - start) * 1000

    start = time.time()
    hash2 = hash_password(password, rounds=12)
    bcrypt_time2 = (time.time() - start) * 1000

    print(f"   Hash 1 : {hash1.decode()}")
    print(f"   Hash 2 : {hash2.decode()}")
    print(f"   Time   : ~{bcrypt_time1:.0f} ms per hash")
    print(f"   Salt   : Auto-generated (unique each time ✅)")
    print(f"   Same?  : {hash1 == hash2} (different hashes, same password!)")
    print(f"   Why OK : bcrypt.checkpw() handles comparison correctly")


# ─────────────────────────────────────────────
# SECTION 3: Interactive Demo
# ─────────────────────────────────────────────

def run_interactive_demo():
    """
    Interactive demo: user registers with a password,
    then attempts login — simulating real authentication flow.
    """
    print("\n" + "=" * 60)
    print("  SECURE PASSWORD HASHING DEMO")
    print("  Week 1 – Task 2 | Cybersecurity Internship")
    print("=" * 60)

    print("\n📌 Step 1: REGISTRATION – Hashing your password")
    print("-" * 40)

    # Simulate registration
    plain_password = getpass.getpass("  Enter a password to register: ")

    if len(plain_password) < 8:
        print("  ⚠️  Warning: Password is too short (minimum 8 characters recommended)")

    print(f"\n  ⏳ Hashing with bcrypt (rounds=12)...")
    start = time.time()
    stored_hash = hash_password(plain_password, rounds=12)
    elapsed = (time.time() - start) * 1000

    print(f"\n  ✅ Password hashed successfully!")
    print(f"  🔒 Stored hash : {stored_hash.decode()}")
    print(f"  ⏱️  Time taken  : {elapsed:.0f} ms")
    print(f"\n  💾 [Database would store only this hash — never the plaintext]")

    # Decode hash components for education
    hash_str = stored_hash.decode()
    parts = hash_str.split('$')
    if len(parts) >= 4:
        print(f"\n  📖 Hash breakdown:")
        print(f"     Algorithm : $2b$ (bcrypt version 2b)")
        print(f"     Cost      : {parts[2]} rounds (2^{parts[2]} iterations)")
        print(f"     Salt+Hash : {parts[3][:22]} (salt) + {parts[3][22:]} (hash)")

    # ─── Login Simulation ───
    print("\n\n📌 Step 2: LOGIN – Verifying password")
    print("-" * 40)

    attempts = 3
    for attempt in range(1, attempts + 1):
        print(f"\n  Attempt {attempt}/{attempts}:")
        login_password = getpass.getpass("  Enter password to login: ")

        print(f"  ⏳ Verifying...")
        start = time.time()
        is_valid = verify_password(login_password, stored_hash)
        elapsed = (time.time() - start) * 1000

        if is_valid:
            print(f"  ✅ Login SUCCESSFUL! Password matched.")
            print(f"  ⏱️  Verification time: {elapsed:.0f} ms")
            break
        else:
            remaining = attempts - attempt
            print(f"  ❌ Login FAILED. Incorrect password.")
            if remaining > 0:
                print(f"  ⚠️  {remaining} attempt(s) remaining.")
            else:
                print(f"  🔒 Account locked. Too many failed attempts.")
                print(f"  [In a real system: notify user, trigger cooldown, log IP]")

    # ─── Comparison Demo ───
    show_comparison = input("\n\nWould you like to see algorithm comparison? (y/n): ").strip().lower()
    if show_comparison == 'y':
        compare_hashing_methods(plain_password)


# ─────────────────────────────────────────────
# SECTION 4: Non-Interactive Demo (for logs)
# ─────────────────────────────────────────────

def run_automated_demo():
    """
    Non-interactive demo with hardcoded test cases.
    Used for generating demo_output.txt evidence.
    """
    print("\n" + "=" * 60)
    print("  AUTOMATED DEMO – Password Security")
    print("  Week 1 – Task 2 | Cybersecurity Internship")
    print("=" * 60)

    test_cases = [
        ("weakpass", "Weak password test"),
        ("C0rr3ct-H0rse-B@ttery!", "Strong password test"),
        ("Admin@2025#Secure", "Complex password test"),
    ]

    for password, label in test_cases:
        print(f"\n{'─' * 50}")
        print(f"Test: {label}")
        print(f"Password: {'*' * len(password)} ({len(password)} chars)")

        # Hash
        start = time.time()
        hashed = hash_password(password, rounds=12)
        hash_time = (time.time() - start) * 1000
        print(f"bcrypt Hash: {hashed.decode()}")
        print(f"Hash Time:   {hash_time:.0f} ms")

        # Verify correct password
        result_correct = verify_password(password, hashed)
        print(f"Correct PW:  {'✅ MATCH' if result_correct else '❌ FAIL'}")

        # Verify wrong password
        result_wrong = verify_password("wrongpassword123", hashed)
        print(f"Wrong PW:    {'❌ Should not match!' if result_wrong else '✅ Correctly REJECTED'}")

    # Demonstrate salt uniqueness
    print(f"\n{'─' * 50}")
    print("Salt Uniqueness Test – Same password, different hashes:")
    pw = "SamePassword123!"
    h1 = hash_password(pw)
    h2 = hash_password(pw)
    h3 = hash_password(pw)
    print(f"Hash 1: {h1.decode()}")
    print(f"Hash 2: {h2.decode()}")
    print(f"Hash 3: {h3.decode()}")
    print(f"All different? {h1 != h2 != h3} ✅ (bcrypt auto-generates unique salts)")
    print(f"All verify correctly? {verify_password(pw, h1) and verify_password(pw, h2) and verify_password(pw, h3)} ✅")

    print("\n" + "=" * 60)
    print("  DEMO COMPLETE")
    print("=" * 60)


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("\nSelect mode:")
    print("  1 – Interactive demo (enter your own password)")
    print("  2 – Automated demo  (pre-set test cases, good for logs)")

    choice = input("\nEnter choice (1 or 2): ").strip()

    if choice == "1":
        run_interactive_demo()
    elif choice == "2":
        run_automated_demo()
    else:
        print("Invalid choice. Running automated demo by default.")
        run_automated_demo()
