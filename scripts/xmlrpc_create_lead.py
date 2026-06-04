import xmlrpc.client


# Verbindungseinstellungen fuer lokale Ausfuehrung auf Windows
# Wenn Python direkt auf Windows installiert ist, funktioniert localhost.
url = "http://localhost:8069"

db = "odoo_bewerbung"
username = "admin@example.com"
password = "admin"


# Verbindung zum Odoo Login-Service
common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")


# Benutzer authentifizieren
uid = common.authenticate(db, username, password, {})

if not uid:
    print("Login fehlgeschlagen. Bitte Datenbank, E-Mail und Passwort pruefen.")
    exit()


# Verbindung zum Odoo Objekt-Service
models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")


# Neuen Bewerbung / Lead Datensatz erstellen
lead_id = models.execute_kw(
    db,
    uid,
    password,
    "bewerbung.lead",
    "create",
    [
        {
            "name": "API Demo Lead",
            "email": "api.demo@example.com",
            "phone": "+49 123 456789",
            "company": "External System GmbH",
            "position": "Odoo Entwickler",
            "status": "new",
            "notes": "Dieser Datensatz wurde ueber XML-RPC erstellt.",
        }
    ],
)

print(f"Neuer Lead wurde erstellt. ID: {lead_id}")