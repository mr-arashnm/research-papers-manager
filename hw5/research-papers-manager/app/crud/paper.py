from app.models.paper import Paper
from app.config import db

def create_paper(paper_data, user_id: str):
    paper = Paper(db)
    return paper.create_paper(paper_data, user_id)

def get_paper_by_id(paper_id: str):
    paper = Paper(db)
    return paper.get_paper_by_id(paper_id)

def search_papers(search_term: str = None, sort_by: str = "relevance", order: str = "desc"):
    paper = Paper(db)
    return paper.search_papers(search_term, sort_by, order)