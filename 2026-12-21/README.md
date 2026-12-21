# API Practice and Weather Data Analyzer

## 1. API Practice (`API_Practice.ipynb`)

Simple REST API examples using the `requests` library and [DummyJSON](https://dummyjson.com):

- HTTP methods: GET, POST, PUT, DELETE
- Headers, query parameters and status codes
- JSON parsing and handling
- Exception handling
- Environment variables and API key management
- Logging and code organization

## 2. Weather Data Analyzer (`Weather_Data_Analyzer.ipynb`)

Analyzes today's hourly temperature forecast using the [Open-Meteo API](https://open-meteo.com).

1. Accepts a city name as input.
2. Converts the city name into coordinates (geocoding).
3. Retrieves the hourly temperature forecast.
4. Loads the data into a Pandas DataFrame.
5. Calculates the minimum, maximum and average temperatures.
6. Plots the temperature trend.
7. Exports the data to `weather_data.csv`.

## Setup

1. Install the dependencies:

   ```bash
   pip install requests pandas matplotlib python-dotenv
   ```

2. For the API practice notebook, copy `.env.example` to `.env`. A placeholder value is enough.

3. Open a notebook and run the cells in order.

## Notes

- An internet connection is required.
- Open-Meteo needs no API key for this non-commercial use.
- DummyJSON's POST, PUT and DELETE are simulated, so no data is changed on the server.
- The login example uses DummyJSON's public demo account.
- The 403 and 500 status codes are simulated using [httpbin](https://httpbin.org).
- The `.env` file is not committed to the repository.