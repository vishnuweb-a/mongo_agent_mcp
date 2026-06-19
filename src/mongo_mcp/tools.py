
from fastmcp import FastMCP
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# MongoDB Connection
client = MongoClient(os.getenv("MONGODB_URI"))
db = client[os.getenv("DATABASE_NAME")]

# MCP Instance
mcp = FastMCP("MongoDB MCP")


# =========================
# COLLECTION TOOLS
# =========================

@mcp.tool()
def all_collections():
    """
    Returns all collections in the database.
    """
    try:
        return db.list_collection_names()

    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
def fetch_collection_schema(collection_name: str):
    """
    Returns inferred schema from a sample document.
    """

    try:
        doc = db[collection_name].find_one()

        if not doc:
            return {"error": "Collection is empty"}

        return {
            key: type(value).__name__
            for key, value in doc.items()
        }

    except Exception as e:
        return {"error": str(e)}


# =========================
# READ TOOLS
# =========================

@mcp.tool()
def fetch_collection_data(
    collection_name: str,
    limit: int = 100
):
    """
    Fetch documents from a collection.
    """

    try:
        documents = list(
            db[collection_name]
            .find()
            .limit(limit)
        )

        for doc in documents:
            doc["_id"] = str(doc["_id"])

        return documents

    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
def find_document(
    collection_name: str,
    query: dict
):
    """
    Find a single document.
    """

    try:
        document = db[collection_name].find_one(query)

        if not document:
            return {"message": "Document not found"}

        document["_id"] = str(document["_id"])

        return document

    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
def count_documents(
    collection_name: str,
    query: dict = {}
):
    """
    Count matching documents.
    """

    try:
        count = db[collection_name].count_documents(query)

        return {"count": count}

    except Exception as e:
        return {"error": str(e)}


# =========================
# INSERT TOOL
# =========================

@mcp.tool()
def insert_document(
    collection_name: str,
    document: dict
):
    """
    Insert a document.
    """

    try:
        result = db[collection_name].insert_one(document)

        return {
            "success": True,
            "inserted_id": str(result.inserted_id)
        }

    except Exception as e:
        return {"error": str(e)}


# =========================
# UPDATE TOOL
# =========================

@mcp.tool()
def update_document(
    collection_name: str,
    filter_query: dict,
    update_data: dict
):
    """
    Update matching document.
    """

    try:
        result = db[collection_name].update_one(
            filter_query,
            {"$set": update_data}
        )

        return {
            "matched_count": result.matched_count,
            "modified_count": result.modified_count
        }

    except Exception as e:
        return {"error": str(e)}


# =========================
# DELETE TOOL
# =========================

@mcp.tool()
def delete_document(
    collection_name: str,
    filter_query: dict
):
    """
    Delete matching document.
    """

    try:
        result = db[collection_name].delete_one(
            filter_query
        )

        return {
            "deleted_count": result.deleted_count
        }

    except Exception as e:
        return {"error": str(e)}
    
