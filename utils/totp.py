import hmac
import hashlib
import time
import struct
import base64
import secrets

def generate_secret():
    """Generates a random 32-character Base32 secret key."""
    # Base32 alphabet: A-Z, 2-7
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
    return "".join(secrets.choice(alphabet) for _ in range(32))

def get_totp_token(secret, time_slice=None):
    """
    Calculates the 6-digit TOTP token for a given Base32 secret.
    Matches the algorithm defined in RFC 6238.
    """
    if time_slice is None:
        time_slice = int(time.time() / 30)
    
    try:
        # Standardize base32 padding if missing
        secret = secret.strip().replace(" ", "")
        missing_padding = len(secret) % 8
        if missing_padding:
            secret += "=" * (8 - missing_padding)
            
        key = base64.b32decode(secret, casefold=True)
    except Exception:
        return "000000"
        
    # Pack the time slice as a big-endian 64-bit integer
    msg = struct.pack(">Q", time_slice)
    
    # Calculate HMAC-SHA1
    hs = hmac.new(key, msg, hashlib.sha1).digest()
    
    # Dynamic truncation (RFC 4226)
    offset = hs[19] & 0x0f
    bin_code = struct.unpack(">I", hs[offset:offset+4])[0] & 0x7fffffff
    
    # Generate 6-digit code
    otp = bin_code % 1000000
    return f"{otp:06d}"

def verify_totp_token(secret, token, time_window=1):
    """
    Verifies a TOTP token, allowing for a specified time window drift
    to account for client/server clock desynchronization.
    """
    if not secret or not token:
        return False
        
    token = str(token).strip()
    if len(token) != 6 or not token.isdigit():
        return False
        
    current_time_slice = int(time.time() / 30)
    
    # Search within the time window (default +/- 1 time step, i.e., 30s)
    for i in range(-time_window, time_window + 1):
        if get_totp_token(secret, current_time_slice + i) == token:
            return True
            
    return False
