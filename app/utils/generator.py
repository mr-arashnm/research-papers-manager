from faker import Faker
from app.models.user import User
from app.models.paper import Paper
from app.models.citation import Citation
from app.core.security import get_password_hash
from app.config import db
import random

fake = Faker()

def generate_users(count=100):
    user_model = User(db)
    
    for _ in range(count):
        username = fake.user_name()
        # ensure unique username
        while user_model.find_by_username(username):
            username = fake.user_name()
        
        user_data = {
            "username": username,
            "name": fake.name(),
            "email": fake.email(),
            "password": get_password_hash(fake.password(length=12)),
            "department": fake.job()
        }
        user_model.create_user(user_data)

def generate_papers(count=1000):
    paper_model = Paper(db)
    user_model = User(db)

    # retrieve all users
    users = list(user_model.collection.find({}, {"_id": 1}))
    user_ids = [str(u["_id"]) for u in users]
    
    papers = []
    for _ in range(count):
        paper_data = {
            "title": fake.sentence(nb_words=10),
            "authors": [fake.name() for _ in range(random.randint(1, 5))],
            "abstract": fake.text(max_nb_chars=1000),
            "publication_date": fake.date_between(start_date='-10y').isoformat(),
            "journal_conference": fake.company(),
            "keywords": [fake.word() for _ in range(random.randint(1, 5))],
            "uploaded_by": random.choice(user_ids),
            "views": 0
        }
        
        result = paper_model.collection.insert_one(paper_data)
        papers.append(result.inserted_id)
    
    return papers

def generate_citations(papers, max_citations=5):
    citation_model = Citation(db)
    
    for paper_id in papers:
        # select random papers to cite
        cited_count = random.randint(0, max_citations)
        cited_papers = random.sample(papers, min(cited_count, len(papers)))
        
        for cited_id in cited_papers:
            if cited_id != paper_id:  # جلوگیری از خوداستنادی
                citation_model.collection.insert_one({
                    "paper_id": paper_id,
                    "cited_paper_id": cited_id
                })

def generate_test_data():
    """تولید تمام داده‌های تست"""
    print("Generating users...")
    generate_users(100)
    
    print("Generating papers...")
    papers = generate_papers(1000)
    
    print("Generating citations...")
    generate_citations(papers)
    
    print("Test data generated successfully!")