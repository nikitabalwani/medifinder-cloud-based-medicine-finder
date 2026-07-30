"""
Simple Firebase client wrapper for Firestore with a mocked fallback when credentials are not provided.
Set the environment variable GOOGLE_APPLICATION_CREDENTIALS to the path of your service account JSON file.
"""
import os
import json

USE_FIREBASE = False
try:
    import firebase_admin
    from firebase_admin import credentials, firestore

    # initialize app if credentials provided
    cred_path = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS')
    if cred_path and os.path.exists(cred_path):
        cred = credentials.Certificate(cred_path)
        firebase_admin.initialize_app(cred)
        db = firestore.client()
        USE_FIREBASE = True
    else:
        # try application default
        try:
            firebase_admin.initialize_app()
            db = firestore.client()
            USE_FIREBASE = True
        except Exception:
            USE_FIREBASE = False
except Exception:
    USE_FIREBASE = False


# Mock data used when Firebase isn't configured
MOCK = {
    'inventory': [
        {'name': 'Pain Relief Tablets', 'batch': 'BTCH2023001', 'qty': 500, 'expiry': '2024-12-31', 'status': 'Adequate'},
        {'name': 'Antibiotic Capsules', 'batch': 'BTCH2023002', 'qty': 75, 'expiry': '2024-06-30', 'status': 'Low Stock'},
    ],
   'medicines': [
    {
        'name': 'Paracetamol',
        'category': 'Tablet',
        'stock': 120,
        'pharmacy': 'ABC Medical',
        'location': 'Vadodara'
    },
    {
        'name': 'Dolo 650',
        'category': 'Tablet',
        'stock': 65,
        'pharmacy': 'Apollo Pharmacy',
        'location': 'Ahmedabad'
    },
    {
        'name': 'Crocin',
        'category': 'Tablet',
        'stock': 40,
        'pharmacy': 'MedPlus',
        'location': 'Surat'
    },
    {
        'name': 'Azithromycin',
        'category': 'Antibiotic',
        'stock': 18,
        'pharmacy': 'LifeCare Pharmacy',
        'location': 'Rajkot'
    }
],
    'orders': [
        {'id': '#ORD12345', 'supplier': 'MediCorp Inc.', 'date': '2023-08-15', 'status': 'Completed'},
        {'id': '#ORD12346', 'supplier': 'HealthPlus Supplies', 'date': '2023-08-16', 'status': 'In Transit'},
    ],
    'stats': {
    'total_medicines': 4,
    'registered_pharmacies': 4,
    'medicine_searches': 150,
    'low_inventory': 1,
},
    'suppliers': [
    {
        'name': 'Apollo Pharmacy',
        'phone': '9876543210',
        'email': 'apollo@gmail.com',
        'address': 'Vadodara'
    },
    {
        'name': 'MedPlus',
        'phone': '9876543211',
        'email': 'medplus@gmail.com',
        'address': 'Ahmedabad'
    }
],
}


def get_collection(name: str):
    """Return a list/dict from Firestore collection or mock data."""
    if USE_FIREBASE:
        try:
            col = db.collection(name)
            docs = col.stream()
            data = [d.to_dict() for d in docs]
            return data
        except Exception:
            return MOCK.get(name, [])
    else:
        return MOCK.get(name, [])


def add_document(collection: str, data: dict):
    """Add a document to Firestore collection or update mock data.

    Returns the document id (or True for mock append).
    """
    if USE_FIREBASE:
        try:
            doc_ref = db.collection(collection).add(data)
            # doc_ref is a tuple (reference, write_time) for admin SDK; return id if possible
            try:
                return doc_ref[0].id
            except Exception:
                return True
        except Exception:
            return False
    else:
        # append to mock list to simulate a write
        if collection in MOCK and isinstance(MOCK[collection], list):
            MOCK[collection].append(data)
            return True
        else:
            return False

# ---------------- Suppliers ----------------

def get_suppliers():
    if USE_FIREBASE:
        docs = db.collection("suppliers").stream()
        suppliers = []

        for doc in docs:
            data = doc.to_dict()
            data["id"] = doc.id
            suppliers.append(data)

        return suppliers

    return MOCK.get("suppliers", [])


def add_supplier(data):
    if USE_FIREBASE:
        db.collection("suppliers").add(data)
    else:
        if "suppliers" not in MOCK:
            MOCK["suppliers"] = []
        MOCK["suppliers"].append(data)


def delete_supplier(supplier_id):
    if USE_FIREBASE:
        db.collection("suppliers").document(supplier_id).delete()


def update_supplier(supplier_id, data):
    if USE_FIREBASE:
        db.collection("suppliers").document(supplier_id).update(data)