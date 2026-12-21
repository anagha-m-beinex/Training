# API Practice

Simple REST API examples in Python, using the `requests` library and [DummyJSON](https://dummyjson.com).

## Topics covered

- REST APIs and HTTP methods: GET, POST, PUT, DELETE
- HTTP headers: Accept, Content-Type, Authorization (Bearer token)
- Query parameters and status codes
- API integration and JSON parsing, including nested JSON
- Exception handling
- Environment variables and API key management
- Logging
- Code organization using a reusable function

## Setup

1. Install the dependencies:

   ```bash
   pip install requests python-dotenv
   ```

2. Create a `.env` file beside the notebook (dummy value, for practice only),Copy `.env.example` to `.env` and configure the environment
   variables. The sample API key is for practice only.:

   ```
   API_KEY=sample_api_key
   ```

3. Open `API_Practice.ipynb` and run the cells in order.

## Notes

- An internet connection is required.
- DummyJSON's POST, PUT and DELETE are simulated, so no data is changed on the server.
- The login example uses DummyJSON's public demo account.
- The 403 and 500 status codes are simulated using [httpbin](https://httpbin.org).
- The `.env` file is not committed to the repository.
