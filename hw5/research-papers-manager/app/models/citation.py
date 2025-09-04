from bson import ObjectId


class Citation:
    def __init__(self, db):
        self.collection = db["citations"]
    
    def create_citation(self, citation_data):
        return self.collection.insert_one(citation_data)
    
    def count_citations(self, paper_id):
        return self.collection.count_documents({"cited_paper_id": ObjectId(paper_id)})