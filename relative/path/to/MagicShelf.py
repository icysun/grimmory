# Import necessary modules
import json
from .metadata import Metadata

# Define the MagicShelf class
class MagicShelf:
    def __init__(self, shelf_data):
        self.shelf_data = shelf_data

    def filter_books(self, metadata_id=None):
        filtered_books = self.shelf_data

        if metadata_id:
            filtered_books = [book for book in filtered_books if metadata_id in book['metadata_ids']]

        return filtered_books

# Example usage
if __name__ == '__main__':
    # Load shelf data from a JSON file or other source
    shelf_data = [{'title': 'Book 1', 'metadata_ids': ['hbk123', 'ebook456']}, {'title': 'Book 2', 'metadata_ids': ['ebook789']}]
    magic_shelf = MagicShelf(shelf_data)
    # Filter books by Hardcover ID
    hardcover_books = magic_shelf.filter_books(metadata_id='hbk123')
    print(json.dumps(hardcover_books, indent=2))