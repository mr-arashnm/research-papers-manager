from app.config import db, redis_client
from bson import ObjectId
import json

def sync_view_counts():
    """Synchronize view counts from Redis to MongoDB"""
    try:
        # retrieve all keys related to paper views
        keys = redis_client.keys("paper_views:*")
        
        if not keys:
            print("No view counts to sync")
            return
        
        print(f"Syncing {len(keys)} view counts...")
        
        for key in keys:
            try:
                # extract paper_id from key
                paper_id = key.decode().split(":")[1]
                
                # get view count from Redis
                view_count = redis_client.get(key)
                if view_count:
                    view_count = int(view_count)
                    # update MongoDB
                    result = db.papers.update_one(
                        {"_id": ObjectId(paper_id)},
                        {"$inc": {"views": view_count}}
                    )
                    
                    if result.modified_count > 0:
                        print(f"Updated views for paper {paper_id}: +{view_count}")

                    # reset Redis counter
                    redis_client.set(key, 0)
                else:
                    # if no value exists, delete the key
                    redis_client.delete(key)
                    
            except Exception as e:
                print(f"Error syncing views for {key}: {e}")
                continue
        
        print("View counts sync completed")
        
    except Exception as e:
        print(f"Error in sync_view_counts: {e}")