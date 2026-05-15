# database.py
import firebase_admin
from firebase_admin import credentials, firestore
import os

# Path to the service account key
SERVICE_ACCOUNT_KEY = 'clubcampestreerandeni-b9470-firebase-adminsdk-fbsvc-3d48e33405.json'

def initialize_firebase():
    """Initializes the Firebase app."""
    if not firebase_admin._apps:
        cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
        firebase_admin.initialize_app(cred)
    return firestore.client()

db = initialize_firebase()

def get_all(collection_name):
    """Retrieves all documents from a collection."""
    docs = db.collection(collection_name).stream()
    return [{**doc.to_dict(), 'id': doc.id} for doc in docs]

def add_document(collection_name, data):
    """Adds a new document to a collection."""
    _, doc_ref = db.collection(collection_name).add(data)
    return doc_ref.id

def update_document(collection_name, doc_id, data):
    """Updates an existing document."""
    db.collection(collection_name).document(doc_id).update(data)

def delete_document(collection_name, doc_id):
    """Deletes a document."""
    db.collection(collection_name).document(doc_id).delete()

def get_document(collection_name, doc_id):
    """Retrieves a single document."""
    doc = db.collection(collection_name).document(doc_id).get()
    if doc.exists:
        return {**doc.to_dict(), 'id': doc.id}
    return None

def seed_menu(menu_data):
    """Seeds the products collection if it's empty."""
    products = db.collection('products').limit(1).get()
    if not products:
        print("Seeding database with menu items...")
        for item in menu_data:
            db.collection('products').add(item)
        print("Seeding complete.")
    else:
        print("Database already contains products. Skipping seed.")
