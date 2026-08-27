# DETAILS — FastAPI Task Manager

## ✅ Usage (Iska sahi use kaise karein)
- Personal ya small-team **to-do/task management** backend ke roop mein.
- Portfolio/interview demo: "main JWT auth aur secure CRUD API bana sakta hoon"
  dikhane ke liye.
- Ek **starting template** ke roop mein bade backend projects (e-commerce,
  booking system, etc.) banane ke liye — models aur auth pattern reuse karke.
- Learning purpose: FastAPI, JWT, password hashing, SQLAlchemy ORM seekhne ke
  liye.

## ⚠️ Harm / Potential Risks (Iske galat use se kya nuksan ho sakta hai)
- **Default SECRET_KEY risk**: Agar aap `auth.py` mein diya default
  `SECRET_KEY` production mein change nahi karte, to koi bhi attacker
  fake JWT tokens bana kar aapke system mein unauthorized access le sakta hai.
- **No rate-limiting**: Login/register endpoints par koi rate-limit nahi hai —
  isse **brute-force password attacks** possible hain agar publicly expose
  kiya jaye.
- **No HTTPS enforcement**: Agar yeh API HTTP (non-encrypted) par publicly
  deploy ki jaye, to JWT tokens aur passwords network par intercept ho sakte
  hain (man-in-the-middle attack).
- **SQLite limitation**: High-traffic production use ke liye SQLite suitable
  nahi — data corruption/locking issues ho sakte hain concurrent writes mein.
- **No email verification / password reset flow**: Agar isse real users ke
  liye use kiya jaye bina in features ke, to account-recovery security gaps
  ban sakte hain.

## 🚫 Un-usage (Iska use kahan NAHI karna chahiye)
- **Production mein bina SECRET_KEY change kiye** — kabhi bhi default/demo
  secret key ke saath live/public deploy mat karo.
- **Sensitive data storage** (payment info, health records, government IDs)
  ke liye bina proper encryption, compliance review (jaise GDPR/PCI-DSS) ke.
- **High-traffic/enterprise scale** applications mein bina PostgreSQL jaise
  production-grade database aur proper infra (load balancing, monitoring) ke.
- **Multi-tenant SaaS product** ke core auth system ke roop mein bina
  additional security layers (rate-limiting, 2FA, audit logging, refresh
  tokens) add kiye.
- **Automated/unsupervised systems** jo bina human oversight ke sensitive
  actions perform karte hon.

## 📄 Disclaimer
Yeh ek educational/portfolio project hai jo core concepts (JWT auth, CRUD,
ORM) demonstrate karta hai. Real production deployment se pehle security
audit, environment-based secrets management, HTTPS, aur rate-limiting
zaroor add karein.
