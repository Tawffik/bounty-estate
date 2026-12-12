"""TLS helpers for the HTTPS path.

Two jobs:
  * mint a self-signed certificate for a local HTTPS target, so the harness can
    prove TLS capture without touching the internet;
  * read mitmproxy's CA and return its SPKI hash, which is what Chrome needs to
    accept exactly that one certificate instead of turning TLS checking off.
"""
import base64
import datetime
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID


def make_self_signed(dirpath, host="127.0.0.1", days=30):
    """Write a self-signed cert+key for `host`. Returns (cert_path, key_path)."""
    d = Path(dirpath)
    d.mkdir(parents=True, exist_ok=True)
    cert_p, key_p = d / "target-cert.pem", d / "target-key.pem"
    if cert_p.exists() and key_p.exists():
        return str(cert_p), str(key_p)

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, host)])
    now = datetime.datetime.now(datetime.timezone.utc)
    san = x509.SubjectAlternativeName([
        x509.DNSName("localhost"),
        x509.IPAddress(__import__("ipaddress").ip_address("127.0.0.1")),
    ])
    cert = (x509.CertificateBuilder()
            .subject_name(name).issuer_name(name)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - datetime.timedelta(days=1))
            .not_valid_after(now + datetime.timedelta(days=days))
            .add_extension(san, critical=False)
            .sign(key, hashes.SHA256()))
    cert_p.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    key_p.write_bytes(key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.TraditionalOpenSSL,
        serialization.NoEncryption()))
    return str(cert_p), str(key_p)


def spki_sha256_b64(cert_path):
    """base64(sha256(DER SubjectPublicKeyInfo)) for a PEM certificate."""
    cert = x509.load_pem_x509_certificate(Path(cert_path).read_bytes())
    spki = cert.public_key().public_bytes(
        serialization.Encoding.DER,
        serialization.PublicFormat.SubjectPublicKeyInfo)
    return base64.b64encode(_digest(spki)).decode()


def _digest(data):
    h = hashes.Hash(hashes.SHA256())
    h.update(data)
    return h.finalize()
