import time
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from pymongo.operations import SearchIndexModel
from config import Config

class MongoManager:
    def __init__(self):
        self.client = MongoClient(Config.MONGO_URI, server_api=ServerApi('1'))
        self.db = self.client[Config.DB_NAME]
        self.collection = self.db[Config.COLLECTION_NAME]

    def insert_documents(self, docs):
        return self.collection.insert_many(docs)

    def create_vector_index(self):
        search_index_model = SearchIndexModel(
            definition={
                "fields": [{
                    "path": "embedding",
                    "type": "vector",
                    "numDimensions": Config.VECTOR_DIMENSIONS,
                    "similarity": "cosine"
                }]
            },
            name=Config.INDEX_NAME,
            type="vectorSearch"
        )
        self.collection.create_search_index(model=search_index_model)
        self._wait_for_index()

    def _wait_for_index(self):
        print("Waiting for index...")
        while True:
            indices = list(self.collection.list_search_indexes(Config.INDEX_NAME))
            if len(indices) > 0 and indices[0].get("queryable"):
                break
            time.sleep(2)
        print("Index Ready!")

    def vector_search(self, query_embedding, limit=5):
        pipeline = [
            {
                "$vectorSearch": {
                    "index": Config.INDEX_NAME,
                    "path": "embedding",
                    "queryVector": query_embedding,
                    "numCandidates": 100,
                    "limit": limit
                }
            },
            {"$project": {"text": 1, "_id": 0}}
        ]
        return list(self.collection.aggregate(pipeline))