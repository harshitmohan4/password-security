# Password Security & Authentication Fundamentals – Research Report

**Author:** Harshit
**Program:** MCA – Cybersecurity Specialization, Jain University Bangalore
**Task:** Week 1 – Task 2 | Cybersecurity Internship
**Date:** June 2025

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Common Password Attacks](#2-common-password-attacks)
3. [Hashing vs Encryption](#3-hashing-vs-encryption)
4. [Weak vs Strong Password Comparison Matrix](#4-weak-vs-strong-password-comparison-matrix)
5. [Secure Hashing Algorithms](#5-secure-hashing-algorithms)
6. [Best Practices for Password Security](#6-best-practices-for-password-security)
7. [Modern Authentication Mechanisms](#7-modern-authentication-mechanisms)
8. [Conclusion](#8-conclusion)

---

## 1. Introduction

Passwords remain the most widely used authentication mechanism in modern systems. Despite their ubiquity, they are also the most frequently compromised security control. Weak passwords, insecure storage, and predictable patterns make user accounts vulnerable to a wide range of attacks.

This report examines:
- How attackers exploit password weaknesses
- Why secure hashing is essential for credential storage
- What constitutes a strong password
- How modern systems implement secure authentication

---

## 2. Common Password Attacks

### 2.1 Brute Force Attack

**Definition:** An attacker systematically tries every possible combination of characters until the correct password is found.

**How it works:**
- Starts from the shortest possible combinations (`a`, `b`, `c`... `aa`, `ab`...)
- Scales up in length and complexity
- Tools like **Hashcat** or **John the Ripper** automate this at millions of attempts/second

**Example:**
```
Trying: a, b, c ... z, aa, ab ... zz, aaa ...
Password "cat" found after ~17,000 attempts
Password "C@t#2025!" would take centuries
```

**Why it works:** Short, simple passwords have a small **keyspace** (total possible combinations). An 8-character lowercase-only password has only 26⁸ ≈ 200 billion combinations — crackable in minutes with modern GPUs.

**Mitigation:**
- Enforce minimum password length (12+ characters)
- Require mixed character types (upper, lower, digits, symbols)
- Implement account lockout after N failed attempts
- Use CAPTCHA on login forms

---

### 2.2 Dictionary Attack

**Definition:** Instead of trying all combinations, the attacker uses a pre-built wordlist of common passwords, phrases, and leaked credentials.

**How it works:**
- Uses wordlists like **RockYou.txt** (14 million real leaked passwords)
- Also tries common substitutions: `password` → `p@ssw0rd`, `pa55word`
- Combined with rules engines to mutate words automatically

**Example wordlist entries:**
```
123456
password
qwerty
letmein
iloveyou
admin123
Password1!
```

**Why it works:** Studies show over 80% of users choose passwords that appear in common wordlists. The 2021 RockYou2021 leak contained **8.4 billion** unique passwords — most systems' users appear in this list.

**Mitigation:**
- Block commonly used passwords (check against known breach lists — HaveIBeenPwned API)
- Encourage passphrases over single words
- Enforce complexity requirements

---

### 2.3 Credential Stuffing

**Definition:** Attackers take username/password pairs leaked from one data breach and automatically try them on other services, exploiting password reuse.

**How it works:**
1. Attacker obtains a leaked database (e.g., from a breached e-commerce site)
2. Extracts email + password pairs
3. Uses automated tools (like **Sentry MBA** or custom scripts) to test credentials on banking, email, and social media sites
4. Gains access wherever the same password was reused

**Why it works:** Research shows **65% of people reuse passwords** across multiple accounts. One breach effectively compromises all accounts with the same credentials.

**Real-world impact:** The 2020 Disney+ credential stuffing attack compromised thousands of accounts within hours of launch — not because Disney was hacked, but because users reused passwords from other breached services.

**Mitigation:**
- Enforce unique passwords per service (password managers help users do this)
- Implement Multi-Factor Authentication (MFA)
- Monitor for unusual login patterns (new devices, new geolocation)
- Rate limit and bot-detect login endpoints

---

### 2.4 Rainbow Table Attack

**Definition:** A precomputed lookup table that maps common passwords to their hash values, allowing instant hash reversal.

**How it works:**
- Attacker precomputes millions of `password → hash` pairs
- When a hash is stolen from a database, they look it up instantly
- Without salting, `MD5("password")` is always `5f4dcc3b5aa765d61d8327deb882cf99` — easily found in any rainbow table

**Mitigation:**
- Always use **salted hashing** — a unique random value added to each password before hashing makes rainbow tables useless
- Modern algorithms like bcrypt include salting automatically

---

## 3. Hashing vs Encryption

This is one of the most critical distinctions in password security.

### 3.1 Encryption

| Property | Detail |
|----------|--------|
| **Definition** | Two-way transformation — data can be decrypted back |
| **Key required** | Yes — encryption and decryption use a key |
| **Reversible** | ✅ Yes |
| **Use case** | Protecting data in transit (HTTPS), file encryption |
| **Example algorithms** | AES-256, RSA, ChaCha20 |

**Why NOT suitable for passwords:**
If passwords are encrypted, anyone with the encryption key can decrypt and read all passwords. A compromised key = all passwords exposed in plaintext.

---

### 3.2 Cryptographic Hashing

| Property | Detail |
|----------|--------|
| **Definition** | One-way transformation — cannot be reversed |
| **Key required** | No |
| **Reversible** | ❌ No (by design) |
| **Use case** | Password storage, data integrity verification |
| **Example algorithms** | bcrypt, Argon2, scrypt, PBKDF2 |

**Why IDEAL for passwords:**
The server never needs to know your actual password — only whether your input hashes to the same value as the stored hash. Even if the database is stolen, attackers get only hashes, not passwords.

---

### 3.3 Side-by-Side Comparison

| Feature | Encryption | Hashing |
|---------|-----------|---------|
| Reversible | Yes | No |
| Requires key | Yes | No |
| Same input = same output | Yes | Yes (+ salt makes it unique) |
| Database breach impact | All passwords exposed if key leaked | Only hashes exposed (hard to crack if bcrypt) |
| Correct use for passwords | ❌ No | ✅ Yes |
| Speed | Fast | Intentionally slow (bcrypt) |

> **Key Insight:** Hashing is intentionally slow for password storage (bcrypt takes ~100ms per hash). This is a feature — it makes brute-force attacks computationally expensive.

---

## 4. Weak vs Strong Password Comparison Matrix

| Criteria | Weak Password | Strong Password |
|----------|--------------|----------------|
| **Example** | `john1990` | `Jx#9mP!qL2@vR7` |
| **Length** | 8 characters | 15+ characters |
| **Character types** | Lowercase + digits only | Upper + lower + digits + symbols |
| **Dictionary words** | Contains real name + birth year | No dictionary words |
| **Pattern** | Predictable (name+year) | Random, no pattern |
| **Reuse** | Used on 5+ sites | Unique per site |
| **Time to crack (GPU)** | < 1 hour | Millions of years |
| **Keyspace** | ~3.5 billion | 10⁴⁰+ combinations |
| **Passphrase alternative** | ❌ N/A | `Correct-Horse-Battery-Staple!7` |
| **MFA enabled** | ❌ No | ✅ Yes |

### Password Strength by Length (Lowercase only, GPU attack)

| Length | Combinations | Time to Crack |
|--------|-------------|---------------|
| 6 chars | 308 million | < 1 second |
| 8 chars | 208 billion | ~3 minutes |
| 10 chars | 141 trillion | ~1 day |
| 12 chars | 95 quadrillion | ~2 years |
| 15 chars | 1.6 × 10²¹ | Millions of years |

> Adding uppercase, digits, and symbols multiplies the keyspace exponentially.

---

## 5. Secure Hashing Algorithms

### 5.1 Algorithms to AVOID for Passwords

| Algorithm | Problem |
|-----------|---------|
| MD5 | Fast (billions/sec), rainbow tables exist, broken |
| SHA-1 | Fast, collision vulnerabilities, not designed for passwords |
| SHA-256 | Still too fast for passwords — not designed for password hashing |
| Plain SHA-512 | Same issue — speed is the enemy here |

### 5.2 Recommended Password Hashing Algorithms

| Algorithm | Salt | Tunable Cost | Memory Hard | Recommended |
|-----------|------|-------------|-------------|-------------|
| **bcrypt** | ✅ Auto | ✅ Work factor | ❌ No | ✅ Yes (most widely used) |
| **Argon2id** | ✅ Auto | ✅ Time + memory | ✅ Yes | ✅ Yes (modern standard) |
| **scrypt** | ✅ Auto | ✅ Time + memory | ✅ Yes | ✅ Yes |
| **PBKDF2** | ✅ Yes | ✅ Iterations | ❌ No | ✅ Acceptable (FIPS compliant) |

**bcrypt is used in this project** — it is the most battle-tested and widely supported option across languages and frameworks.

---

## 6. Best Practices for Password Security

### For Developers

1. **Never store plaintext passwords** — always hash with bcrypt/Argon2
2. **Always use salts** — bcrypt handles this automatically
3. **Set an appropriate work factor** — bcrypt rounds=12 is a good baseline (adjust as hardware improves)
4. **Use HTTPS** — never transmit passwords over unencrypted connections
5. **Implement account lockout** — after 5–10 failed attempts, temporarily lock
6. **Rate limit login endpoints** — prevent automated attacks
7. **Check against breach databases** — reject passwords found in HaveIBeenPwned
8. **Log security events** — failed logins, password resets, suspicious IPs

### For Users

1. Use a **password manager** (Bitwarden, 1Password) — generates and stores unique passwords
2. Enable **Multi-Factor Authentication (MFA)** on all important accounts
3. Use **passphrases** — `Mountain$Balloon#River9` is memorable and strong
4. Never **reuse passwords** across sites
5. Regularly **check breach databases** — haveibeenpwned.com

---

## 7. Modern Authentication Mechanisms

### 7.1 Multi-Factor Authentication (MFA)

Combines two or more of:
- **Something you know** – password or PIN
- **Something you have** – OTP app (Google Authenticator), hardware key (YubiKey)
- **Something you are** – fingerprint, face recognition

Even if a password is compromised, MFA prevents unauthorized access.

### 7.2 OAuth 2.0 / SSO

Delegates authentication to a trusted provider (Google, GitHub). The application never handles the password directly — reducing risk significantly.

### 7.3 Passwordless Authentication

Emerging standard using:
- **Magic links** – one-time login link via email
- **Passkeys (FIDO2/WebAuthn)** – cryptographic key pairs, no password at all
- **Biometrics** – device-level fingerprint/face unlock

Passkeys are now supported by Apple, Google, and Microsoft — considered the future of authentication.

---

## 8. Conclusion

Password security is a multi-layered problem requiring both technical controls and user education. Key takeaways from this research:

- **Attackers are fast** — brute force and dictionary attacks can crack weak passwords in seconds
- **Hashing ≠ Encryption** — passwords must be hashed (one-way), never encrypted (reversible)
- **bcrypt is the standard** — with auto-salting and tunable cost factor, it remains the most practical choice
- **Password alone is not enough** — MFA, rate limiting, and breach detection are essential layers

The accompanying Python script demonstrates these concepts in a practical, working implementation.

---

*Report prepared as part of Cybersecurity Internship – Week 1, Task 2*
*All research is original and based on OWASP guidelines, NIST SP 800-63B, and industry best practices*
