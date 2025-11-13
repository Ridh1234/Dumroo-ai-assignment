# Dumroo Admin AI

## Overview

Dumroo Admin AI is an intelligent administrative assistant that enables administrators to query student data using natural language. The system leverages Google's Gemini LLM through LangChain to transform plain-English questions into structured database queries, while enforcing role-based access control to ensure data security and compliance.

# Architecture Diagram
## Architecture Diagram

Below is the high-level system architecture illustrating how Dumroo Admin AI processes natural-language queries, interacts with the LLM, enforces access control, and retrieves data:

![Architecture Diagram](https://raw.githubusercontent.com/Ridh1234/Dumroo-ai-assignment/main/Architecture%20diagram.png)

## Key Features

### Natural Language Processing
- Converts conversational queries into structured filters using Gemini (Google Generative AI) via LangChain
- Supports multiple query types including homework status, performance metrics, quiz schedules, and general data listing
- Intelligent fallback mechanisms when LLM parsing is unavailable or fails

### Security and Access Control
- Role-based data scoping by grade, class, and region
- Automatic filter enforcement based on user permissions
- Row-level security to restrict data access appropriately

### User Interface
- Interactive Streamlit-based frontend with chat-like conversation history
- Mock authentication system for demonstration purposes
- Real-time query processing and result display

## Technology Stack

### Backend
- **FastAPI** - High-performance REST API framework
- **Pandas** - Data manipulation and analysis
- **Python 3.10+** - Core programming language

### AI/ML
- **LangChain** - LLM orchestration framework
- **Google Gemini** - Large language model for natural language understanding

### Frontend
- **Streamlit** - Interactive web application framework

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git (optional, for version control)

## Installation

### 1. Clone or Download the Repository

If using Git:
```powershell
git clone <repository-url>
cd "Dumroo ai developer assignment"
```

### 2. Create Virtual Environment

Create and activate a Python virtual environment to isolate dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

Install all required Python packages:

```powershell
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root directory with the following variables:

```env
# Required: Your Google Gemini API key
GEMINI_API_KEY=your_api_key_here

# Optional: Enable/disable LLM functionality
USE_LLM=true

# Optional: Timeout for LLM requests (in seconds)
LLM_TIMEOUT_SECONDS=6
```

**Note:** To obtain a Gemini API key, visit [Google AI Studio](https://makersuite.google.com/app/apikey).

## Running the Application

The application consists of two components that need to be run simultaneously:

### 1. Start the FastAPI Backend

Open a terminal and run:

```powershell
uvicorn src.backend.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`. You can access the interactive API documentation at `http://localhost:8000/docs`.

### 2. Start the Streamlit Frontend

Open a second terminal and run:

```powershell
streamlit run src/frontend/app.py
```

The web interface will automatically open at `http://localhost:8501`.

**Configuration:** If the API is running on a different port or host, set the `API_URL` environment variable:

```powershell
$env:API_URL="http://localhost:8000"
streamlit run src/frontend/app.py
```

## Usage Examples

Once both the backend and frontend are running, you can interact with the system using natural language queries:

### Homework Management
```
Which students haven't submitted their homework yet?
Show me all students with pending homework in Grade 8
List students who are missing homework submissions
```

### Performance Analysis
```
Show me performance data for Grade 8 from last week
Display students with performance below 70% this month
Which students improved their performance in the last two weeks?
```

### Quiz Scheduling
```
List all upcoming quizzes scheduled for next week
Show me quizzes planned for Grade 10 in the next month
What quizzes are scheduled for this week?
```

### General Queries
```
Show all students in my class
List students from the North region
Display all Grade 9 students
```

## Project Structure

```
.
├── data/
│   └── students.csv              # Sample student data
├── notebooks/
│   └── demo.ipynb                # Demonstration notebook
├── scripts/
│   └── generate_data.py          # Data generation utilities
├── src/
│   ├── backend/
│   │   ├── access_control.py     # Role-based access control logic
│   │   ├── data_loader.py        # Data loading and management
│   │   ├── main.py               # FastAPI application entry point
│   │   ├── models.py             # Pydantic models and schemas
│   │   └── query_parser.py       # Query parsing and LLM integration
│   ├── common/
│   │   ├── cache.py              # Caching utilities
│   │   ├── config.py             # Configuration management
│   │   └── date_utils.py         # Date parsing helpers
│   ├── frontend/
│   │   └── app.py                # Streamlit user interface
│   └── llm/
│       └── gemini_client.py      # Gemini API client wrapper
├── tests/
│   ├── test_access.py            # Access control tests
│   └── test_parser.py            # Query parser tests
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Architecture

### Query Processing Flow

1. **User Input**: Administrator enters a natural language query through the Streamlit interface
2. **Authentication**: System validates user credentials and retrieves role-based permissions
3. **LLM Processing**: Query is sent to Gemini via LangChain for intent classification and parameter extraction
4. **Access Control**: User's scope (grade/class/region) is applied to filter results
5. **Data Retrieval**: Filtered query is executed against the data source
6. **Response**: Results are returned and displayed in the frontend interface

### Data Management

The system currently uses a CSV-based data storage mechanism located at `data/students.csv`. All data access operations are centralized in `src/backend/data_loader.py`, making it straightforward to migrate to a database system in the future.

### LLM Integration

The query parser leverages Google's Gemini model to:
- Classify query intent (homework status, performance analysis, quiz schedule, etc.)
- Extract relevant parameters (dates, grades, subjects)
- Generate structured filters for data retrieval

The system includes fallback logic for scenarios where LLM processing is unavailable or times out.

## Testing

Run the test suite to verify system functionality:

```powershell
# Install testing dependencies (if not already installed)
pip install pytest

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_access.py
pytest tests/test_parser.py
```

## Configuration Options

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `GEMINI_API_KEY` | Google Gemini API authentication key | None | Yes (if USE_LLM=true) |
| `USE_LLM` | Enable/disable LLM-based query parsing | true | No |
| `LLM_TIMEOUT_SECONDS` | Maximum time to wait for LLM response | 6 | No |
| `API_URL` | Backend API endpoint URL | http://localhost:8000 | No |

### Fallback Mode

When `USE_LLM` is set to `false` or the LLM is unavailable, the system uses a rule-based fallback parser that detects common query patterns and date phrases.

## Future Enhancements

### Short-term Improvements
- **Advanced Date Parsing**: Integrate `dateparser` library for robust natural language date interpretation
- **Enhanced Error Handling**: Implement comprehensive error messages and recovery strategies
- **Query History**: Persist conversation history across sessions
- **Export Functionality**: Enable CSV/Excel export of query results

### Medium-term Goals
- **Database Integration**: Migrate from CSV to a proper database system (PostgreSQL/MySQL) using SQLAlchemy
- **Authentication System**: Implement JWT-based authentication with secure user management
- **Vector Search**: Add vector-based semantic search for schema documentation and query suggestions
- **Multi-language Support**: Extend natural language processing to support multiple languages

### Long-term Vision
- **Advanced Analytics**: Integration with data visualization tools for trend analysis
- **Real-time Notifications**: Alert system for critical student performance metrics
- **Mobile Application**: Native mobile interface for administrators
- **Integration APIs**: Connect with existing school management systems
- **Advanced AI Capabilities**: Multi-turn conversations and context-aware follow-up questions

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Troubleshooting

### Common Issues

**Issue**: LLM timeout errors
- **Solution**: Increase `LLM_TIMEOUT_SECONDS` or set `USE_LLM=false` to use fallback parser

**Issue**: API connection refused
- **Solution**: Ensure the FastAPI backend is running on port 8000

**Issue**: Missing dependencies
- **Solution**: Verify virtual environment is activated and run `pip install -r requirements.txt`

**Issue**: Gemini API key errors
- **Solution**: Verify your API key is correctly set in the `.env` file

## License

This project is provided as-is for demonstration and educational purposes.

## Support

For questions, issues, or feature requests, please open an issue in the project repository.

---

**Note**: This is a demonstration project. For production deployment, ensure proper security measures, authentication, and data protection mechanisms are implemented.
