"""Script to clean the vector database (ChromaDB collection)."""

import os
import sys
import argparse

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rag.vectorstore import clear_collection, delete_collection, get_chromadb_client
from config.settings import COLLECTION_NAME as DEFAULT_COLLECTION_NAME


def main():
    """Main function to handle command line arguments."""
    parser = argparse.ArgumentParser(
        description="Clean the vector database (ChromaDB collection)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Clear all documents from the default collection (keeps collection)
  python clean_vectorstore.py

  # Clear all documents from a specific collection
  python clean_vectorstore.py --collection my-collection

  # Delete the entire collection (removes collection completely)
  python clean_vectorstore.py --delete-collection

  # Delete a specific collection
  python clean_vectorstore.py --delete-collection --collection my-collection

  # List all collections
  python clean_vectorstore.py --list-collections
        """
    )
    
    parser.add_argument(
        "--collection",
        type=str,
        default=None,
        help=f"Collection name to clean (default: {DEFAULT_COLLECTION_NAME})"
    )
    
    parser.add_argument(
        "--delete-collection",
        action="store_true",
        help="Delete the entire collection instead of just clearing documents"
    )
    
    parser.add_argument(
        "--list-collections",
        action="store_true",
        help="List all collections in the database"
    )
    
    args = parser.parse_args()
    
    # Determine collection name
    collection_name = args.collection if args.collection else DEFAULT_COLLECTION_NAME
    
    try:
        if args.list_collections:
            # List all collections
            client = get_chromadb_client()
            collections = client.list_collections()
            
            if not collections:
                print("No collections found in the database.")
                return
            
            print(f"\nFound {len(collections)} collection(s):")
            print("-" * 50)
            for col in collections:
                count = col.count()
                print(f"  - {col.name}: {count} documents")
            print("-" * 50)
            return
        
        if args.delete_collection:
            # Delete entire collection
            print(f"Deleting collection '{collection_name}'...")
            confirm = input(f"⚠️  This will permanently delete collection '{collection_name}'. Continue? (yes/no): ")
            if confirm.lower() not in ['yes', 'y']:
                print("Cancelled.")
                return
            
            delete_collection(collection_name)
        else:
            # Clear all documents from collection
            print(f"Clearing all documents from collection '{collection_name}'...")
            confirm = input(f"⚠️  This will delete all documents from '{collection_name}'. Continue? (yes/no): ")
            if confirm.lower() not in ['yes', 'y']:
                print("Cancelled.")
                return
            
            deleted_count = clear_collection(collection_name)
            if deleted_count > 0:
                print(f"\n✅ Successfully cleared {deleted_count} documents from '{collection_name}'")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

