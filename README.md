# GitHub Search Bot

A web application built with NiceGUI to search and display GitHub repositories using the GitHub API.

## Features

- Search GitHub repositories by keywords
- Display repository information including owner, creation date, and description
- Paginated results with "Next" button for loading more repositories
- Clean, responsive UI with card-based layout
- Real-time search notifications

## Requirements

- Python 3.7+
- nicegui
- requests


## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd github_search
```

2. Install dependencies:
```bash
pip install nicegui requests
```

## Usage

Run the application:

```bash
python gtithub_search.py
```

Open your browser and navigate to `http://localhost:8082` (or the port specified in the script).

Enter a search query in the input field and click "Search" to find GitHub repositories.

## API Usage

The application uses the GitHub Search API to fetch repository data. Results are sorted by star count in descending order.

## Screen samples
Whatever port you run this code the output will be something similar to below:http://localhost:8082

<img width="706" height="805" alt="image" src="https://github.com/user-attachments/assets/2eef7c27-3457-4f7c-b805-a202e3e1362c" />

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the [MIT License](LICENSE).
