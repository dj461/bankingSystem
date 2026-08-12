import hashlib
from databaseConnection import DbConnect


class User:
    """Represents a bank customer. Handles registration and login."""

    def __init__(self, user_id, username,fname,surname, email):
        self.user_id   = user_id
        self.username  = username
        self.fname = fname
        self.surname = surname
        self.email  = email

    def __str__(self):
        return f"User({self.username}, {self.fname})"

    # ── Static helper: hash passwords ────────────────────
    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    # ── Class method: register a new user ────────────────
    @classmethod
    def register(cls, username,fname,surname,email,password ):
        cursor = DbConnect.get_cursor()
        conn   = DbConnect.get_connection()
        try:
            hashed = cls.hash_password(password)
            cursor.execute(
                "INSERT INTO user (username,fname,surname,email,password) VALUES (%s,%s,%s,%s,%s)",
                (username,fname,surname, email,hashed)
            )
            conn.commit()
            print(f"✅ Account registered for {fname}. Please log in.")
            return True
        except Exception as e:
            print(f"❌ Registration failed: {e}")
            return False

    # ── Class method: login ──────────────────────────────
    @classmethod
    def login(cls, username, password):
        cursor = DbConnect.get_cursor()
        hashed = cls.hash_password(password)
        cursor.execute(
            "SELECT * FROM user WHERE username=%s AND password=%s",
            (username, hashed)
        )
        row = cursor.fetchone()
        if row:
            print(f"✅ Welcome back, {row['fname']}!")
            return cls(row['userid'], row['username'], row['fname'],row['surname'],row['email'])
        print("❌ Invalid username or password.")
        return None