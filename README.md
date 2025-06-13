# Jobs Crawl

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Scrapy](https://img.shields.io/badge/Scrapy-2.13+-red.svg)
![Dash](https://img.shields.io/badge/Dash-3.0+-black.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.2+-blue.svg)
![Poetry](https://img.shields.io/badge/Poetry-2.0+-orange.svg)

A web scraping project to collect and visualize AWS job listings, with a focus on UK software development roles.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Scrapy Spiders**: Automated crawling of Amazon AWS job listings via their API.
- **UK Software Focus**: Specialized spider for UK-based software development jobs.
- **Dash Web App**: Interactive web interface to view and sort job listings.
- **Data Export**: Outputs in JSON Lines and CSV formats.
- **Real-time Updates**: Refresh button in the app to re-run the spider.
- **Pagination Handling**: Automatically follows API pagination for complete data collection.

## Installation

### Prerequisites

- Python 3.12 or higher
- Poetry (for dependency management)

### Steps

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd jobs-crawl
   ```

2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```

3. (Optional) Activate the virtual environment:
   ```bash
   poetry shell
   ```

## Usage

### Running the Spider

To scrape AWS jobs:

```bash
poetry run scrapy crawl aws_jobs
```

To scrape UK software jobs specifically:

```bash
poetry run scrapy crawl aws_uk_software
```

The scraped data will be saved to `aws_jobs.jsonl` or `aws_uk_software.jsonl` respectively.

### Running the Web Viewer

To view the scraped jobs in a web interface:

```bash
python jobs_viewer/app.py
```

Then open your browser to `http://localhost:8050` to see the Dash app with the job listings table.

### Refreshing Data

In the web app, click the "Refresh now" button to re-run the UK software spider and update the data.

## Project Structure

```
jobs-crawl/
├── crawler/
│   ├── __init__.py
│   ├── items.py
│   ├── middlewares.py
│   ├── pipelines.py
│   ├── settings.py
│   └── spiders/
│       ├── __init__.py
│       ├── aws_jobs.py
│       └── aws_uk_sw.py
├── jobs_viewer/
│   ├── app.py
│   └── aws_uk_jobs.csv
├── aws_uk_software.jsonl
├── aws_jobs.jsonl
├── pyproject.toml
├── poetry.lock
├── scrapy.cfg
├── .gitignore
└── README.md
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.

## 👤 Author

Tarun Kashyap  
GitHub: [@tarunk42](https://github.com/tarunk42)  
LinkedIn: [tarun-kashyap](https://www.linkedin.com/in/tarun-kashyap/)  
Website: [tarunk42.github.io](https://tarunk42.github.io/)
