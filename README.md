# Cafe & WiFi Website ☕

A simple Flask-based website that helps users discover cafes and check their WiFi availability and coffee prices.

## Features

- Browse cafe listings with images.
- Search cafes by name or location.
- View coffee prices and WiFi availability.
- Suggest new cafes through a submission form.
- Save new cafe details permanently using CSV storage.
- Validate coffee prices to prevent zero or negative values.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- CSV

## Installation

1. Clone this repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate into the project folder:

   ```bash
   cd CafeWifiWebsite
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Open your browser and visit:

   `http://127.0.0.1:5000`

## Project Structure

```text
CafeWifiWebsite/
├── app.py
├── cafes.csv
├── requirements.txt
├── templates/
│   ├── index.html
│   └── add_cafe.html
└── static/
    └── style.css
```

## Note

This project was created as a Python learning project. The cafe listings are sample data.

## Author

Created as part of the 100 Days of Code Python course.