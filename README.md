# Cricket Data Pipeline 🏏

An end-to-end data engineering pipeline that fetches live cricket match data and stores it in MySQL.

## What it does
- Fetches live cricket match data from CricketData API
- Transforms and cleans the data
- Loads it into a MySQL database automatically

## Tech Stack
- Python
- MySQL
- REST API
- Git

## Project Structure
- `extract.py` - Fetches data from Cricket API
- `transform.py` - Cleans and shapes the data
- `load.py` - Saves data to MySQL
- `pipeline.py` - Runs the full ETL pipeline

## How to run
1. Install dependencies: `pip install requests mysql-connector-python`
2. Add your API key in `pipeline.py`
3. Run the pipeline: `python pipeline.py`