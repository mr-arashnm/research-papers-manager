from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime
from app.config import db

class Paper:
    def __init__(self, db):
        self.collection = db["papers"]
        # create index for full-text search
        self.collection.create_index([
            ("title", "text"),
            ("abstract", "text"),
            ("keywords", "text")
        ])
    
    def create_paper(self, paper_data, user_id):
        try:
            # convert date to ISO format
            pub_date = datetime.fromisoformat(paper_data.publication_date)
            
            # create paper document
            paper_doc = {
                "title": paper_data.title,
                "authors": paper_data.authors,
                "abstract": paper_data.abstract,
                "publication_date": pub_date,
                "journal_conference": paper_data.journal_conference,
                "keywords": paper_data.keywords,
                "uploaded_by": ObjectId(user_id),
                "views": 0
            }
            
            # save paper to database
            result = self.collection.insert_one(paper_doc)
            paper_id = result.inserted_id

            # create citations
            from app.models.citation import Citation
            citation = Citation(db)
            for cited_id in paper_data.citations:
                citation.collection.insert_one({
                    "paper_id": paper_id,
                    "cited_paper_id": ObjectId(cited_id)
                })
            
            return paper_id
        except Exception as e:
            print(f"Error creating paper: {e}")
            raise e
    
    def get_paper_by_id(self, paper_id):
        try:
            paper = self.collection.find_one({"_id": ObjectId(paper_id)})
            if not paper:
                return None
            
            
            # get citation count
            from app.models.citation import Citation
            citation = Citation(db)
            citation_count = citation.collection.count_documents({
                "cited_paper_id": ObjectId(paper_id)
            })
            
            # get view count
            from app.core.cache import get_view_count
            view_count = get_view_count(paper_id)
            
            # change ObjectId to string
            paper["id"] = str(paper["_id"])
            paper.pop("_id", None)
            
            # change publication_date to ISO format string
            if isinstance(paper.get("publication_date"), datetime):
                paper["publication_date"] = paper["publication_date"].isoformat()
            
            # convert uploaded_by to string
            if isinstance(paper.get("uploaded_by"), ObjectId):
                paper["uploaded_by"] = str(paper["uploaded_by"])
            
            return {
                **paper,
                "citation_count": citation_count,
                "views": view_count
            }
        except Exception as e:
            print(f"Error getting paper: {e}")
            raise e
    
    def search_papers(self, search_term=None, sort_by="relevance", order="desc"):
        try:
            # if search term exists
            if search_term:
                query = {"$text": {"$search": search_term}}
                projection = {
                    "title": 1,
                    "authors": 1,
                    "publication_date": 1,
                    "journal_conference": 1,
                    "keywords": 1,
                    "score": {"$meta": "textScore"}
                }
            else:
                query = {}
                projection = {
                    "title": 1,
                    "authors": 1,
                    "publication_date": 1,
                    "journal_conference": 1,
                    "keywords": 1
                }

            # sorting
            if sort_by == "relevance" and search_term:
                sort = [("score", {"$meta": "textScore"})]
            elif sort_by == "publication_date":
                sort = [("publication_date", -1 if order == "desc" else 1)]
            else:
                sort = [("_id", -1 if order == "desc" else 1)]

            # execute query
            cursor = self.collection.find(query, projection).sort(sort)

            # convert results to list with required fields
            papers = []
            for doc in cursor:
                paper_data = {
                    "id": str(doc["_id"]),
                    "title": doc.get("title", ""),
                    "authors": doc.get("authors", []),
                    "publication_date": doc.get("publication_date").isoformat() if isinstance(doc.get("publication_date"), datetime) else doc.get("publication_date", ""),
                    "journal_conference": doc.get("journal_conference", ""),
                    "keywords": doc.get("keywords", [])
                }
                
                papers.append(paper_data)
            
            return {"papers": papers}
        except Exception as e:
            print(f"Error searching papers: {e}")
            raise e