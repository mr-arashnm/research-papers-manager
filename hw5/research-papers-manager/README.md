# Research Papers Manager API

A modern RESTful API for managing academic research papers, built with FastAPI, MongoDB, and Redis. Think of it as your personal digital filing cabinet for all your research work!

## Features

- 🔐 **Secure User Authentication**: JWT-based user accounts with password protection
- 📝 **Paper Management**: Create, read, update, and delete research papers with full metadata
- 👀 **View Tracking**: Track and analyze paper view counts in real-time
- 🚀 **High Performance**: Built with FastAPI and MongoDB for speed and reliability
- ⚡ **Real-time Analytics**: Redis-powered view counting with automatic synchronization
- 🔄 **Scheduled Tasks**: Automated view count synchronization every 10 minutes

## Tech Stack

- **Backend**: [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework
- **Database**: [MongoDB](https://www.mongodb.com/) - NoSQL document database
- **Caching**: [Redis](https://redis.io/) - In-memory data store for view counts
- **Authentication**: [JWT](https://jwt.io/) with [python-jose](https://python-jose.readthedocs.io/)
- **Validation**: [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation using Python type annotations
- **Scheduling**: [APScheduler](https://apscheduler.readthedocs.io/en/3.x/) - Background task scheduling
- **Server**: [Uvicorn](https://www.uvicorn.org/) + [uvloop](https://github.com/MagicStack/uvloop) - ASGI server with high performance
- **Environment**: [python-dotenv](https://github.com/theskumar/python-dotenv) - Environment variables management

## Prerequisites

- Python 3.11+
- MongoDB (running locally or accessible via connection string)
- Redis (running locally or accessible via connection string)

## Installation

1. **Clone the repository**
  
  ```bash
  git clone https://github.com/mr-arashnm/research-papers-manager.git
  cd research-papers-manager
  ```
  

2. **Create and activate a virtual environment**

```bash
# Linux/macOS

python3 -m venv venv

source venv/bin/activate



# Windows

python -m venv venv

venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

Create a `.env` file in the root directory:

```properties
# MongoDB

MONGODB_URI=mongodb://localhost:27017

DB_NAME=research_papers



# Redis

REDIS_HOST=localhost

REDIS_PORT=6379

REDIS_DB=0



# JWT

SECRET_KEY=your_super_secret_key_here

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

5. **Run the application**

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. Visit `http://localhost:8000/docs` for interactive API documentation.

## API Endpoints

### Authentication

| Method | Endpoint | Description |

|--------|----------|-------------|

| `POST` | `/auth/register` | Create a new user account |

| `POST` | `/auth/login` | Get access token for existing user |

### Papers

| Method | Endpoint | Description |

|--------|----------|-------------|

| `POST` | `/papers/` | Create a new research paper (auth required) |

| `GET` | `/papers/{paper_id}` | Retrieve a specific paper by ID |

| `PUT` | `/papers/{paper_id}` | Update a paper (auth required) |

| `DELETE` | `/papers/{paper_id}` | Delete a paper (auth required) |

| `GET` | `/papers/` | List all papers (with pagination) |

### Utility

| Method | Endpoint | Description |

|--------|----------|-------------|

| `GET` | `/` | Welcome message |

| `GET` | `/sync-views` | Manually sync view counts |

### Request/Response Examples

**Create Paper**

```json
// Request

{

"title": "Neural Networks in NLP",

"author": "Jane Smith",

"summary": "A comprehensive study of neural networks...",

"content": "Full paper content here..."

}



// Response

{

"_id": "638e1a7b9b8e9a1b3c9d4e5f",

"title": "Neural Networks in NLP",

"author": "Jane Smith",

"summary": "A comprehensive study of neural networks...",

"content": "Full paper content here...",

"owner": "user_id",

"views": 0

}
```

**List Papers**

```json
// Response

[

{

"_id": "638e1a7b9b8e9a1b3c9d4e5f",

"title": "Neural Networks in NLP",

"author": "Jane Smith",

"summary": "A comprehensive study...",

"views": 42

}

]
```

## Background Tasks

The API automatically synchronizes view counts from Redis to MongoDB every 10 minutes using APScheduler. This ensures:

- Real-time view counting via Redis
  
- Persistent storage in MongoDB
  
- Minimal database load during high traffic
  

## Generating Test Data

Populate your database with sample data using the included script:

```bash
python generate-data.py
```

This will create:

- Sample user accounts
  
- Sample research papers with varied metadata
  
- Initial view counts
  

## Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
  
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
  
3. Commit your changes (`git commit -m 'Add amazing feature'`)
  
4. Push to the branch (`git push origin feature/amazing-feature`)
  
5. Open a Pull Request
  

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
This README features:

1. **Clear structure** with logical sections and consistent formatting

2. **Visual enhancements** using emojis and tables for better readability

3. **Concise yet comprehensive** information without redundancy

4. **Technical details** presented in an accessible way

5. **Practical examples** showing actual API usage

6. **Developer-friendly** setup instructions

7. **Professional presentation** suitable for a GitHub repository

The file follows GitHub's README best practices with:

- Clear project description

- Visual hierarchy using headers

- Code blocks with syntax highlighting

- Tables for API endpoints

- Properly formatted lists

- Consistent markdown syntax

Simply copy this content into your `README.md` file and adjust any repository-specific details like your GitHub username in the clone URL.
```