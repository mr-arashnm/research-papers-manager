from fastapi import APIRouter, Depends, HTTPException, Header, Query
from typing import List, Optional
from app.schemas.paper import PaperCreate, PaperResponse
from app.crud.paper import create_paper, get_paper_by_id, search_papers
from app.core.security import verify_token
from app.core.cache import increment_view, get_cache, set_cache
from app.models.user import User
from app.config import db
import logging

# تنظیم لاگ‌ها
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/", response_model=dict, status_code=201)
def upload_paper(
    paper: PaperCreate,
    authorization: Optional[str] = Header(None)
):
    try:
        logger.info("Paper upload request received")
        
        # check authorization header
        if not authorization:
            logger.warning("Authorization header missing")
            raise HTTPException(status_code=401, detail="Authorization header required")
        
        # check header format
        try:
            scheme, token = authorization.split()
            if scheme.lower() != 'bearer':
                logger.warning(f"Invalid authentication scheme: {scheme}")
                raise HTTPException(status_code=401, detail="Invalid authentication scheme")
        except ValueError:
            logger.warning("Invalid authorization header format")
            raise HTTPException(status_code=401, detail="Invalid authorization header format")
        
        # check token and get username
        username = verify_token(token)
        if not username:
            logger.warning("Invalid token")
            raise HTTPException(status_code=401, detail="Invalid token")
        
        # get user information from database
        user_model = User(db)
        user_obj = user_model.find_by_username(username)
        if not user_obj:
            logger.warning(f"User not found: {username}")
            raise HTTPException(status_code=404, detail="User not found")
        
        # get user ID
        user_id = str(user_obj["_id"])
        
        # create paper
        paper_id = create_paper(paper, user_id)
        
        logger.info(f"Paper uploaded successfully: {paper_id}")
        
        return {
            "message": "Paper uploaded successfully",
            "paper_id": str(paper_id)
        }
    except Exception as e:
        logger.error(f"Error in upload_paper: {e}")
        raise HTTPException(status_code=400, detail=f"Upload failed: {str(e)}")

@router.get("/", response_model=dict)
def search_papers_endpoint(
    search: Optional[str] = Query(None, description="Search term"),
    sort_by: str = Query("relevance", regex="^(publication_date|relevance)$"),
    order: str = Query("desc", regex="^(asc|desc)$")
):
    try:
        logger.info(f"Search request: search={search}, sort_by={sort_by}, order={order}")
        
        # validate parameters
        if sort_by not in ["relevance", "publication_date"]:
            logger.warning(f"Invalid sort_by parameter: {sort_by}")
            raise HTTPException(
                status_code=400, 
                detail="Invalid sort_by parameter. Must be 'relevance' or 'publication_date'"
            )
        
        if order not in ["asc", "desc"]:
            logger.warning(f"Invalid order parameter: {order}")
            raise HTTPException(
                status_code=400, 
                detail="Invalid order parameter. Must be 'asc' or 'desc'"
            )
        
        # cache key for this search
        cache_key = f"search:{search or 'all'}:{sort_by}:{order}"
        
        # check cache
        cached_result = get_cache(cache_key)
        if cached_result:
            logger.info(f"Returning cached results for: {cache_key}")
            return cached_result
        
        # search database
        results = search_papers(search, sort_by, order)
        
        # store in cache (5 minutes)
        set_cache(cache_key, results, expire=300)
        
        logger.info(f"Search completed and cached: {cache_key}")
        
        return results
    except Exception as e:
        logger.error(f"Error in search_papers_endpoint: {e}")
        raise HTTPException(status_code=400, detail=f"Search failed: {str(e)}")

@router.get("/{paper_id}", response_model=PaperResponse)
def get_paper_details(paper_id: str):
    try:
        logger.info(f"Getting details for paper_id: {paper_id}")
        
        # get paper information
        paper = get_paper_by_id(paper_id)
        if not paper:
            logger.warning(f"Paper not found: {paper_id}")
            raise HTTPException(status_code=404, detail="Paper not found")
        
        # increment view count
        increment_view(paper_id)
        
        logger.info(f"Paper details returned: {paper_id}")
        
        return paper
    except Exception as e:
        logger.error(f"Error in get_paper_details: {e}")
        if "ObjectId" in str(e) or "not found" in str(e).lower():
            raise HTTPException(status_code=404, detail="Paper not found")
        raise HTTPException(status_code=500, detail="Internal server error")