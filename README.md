# Unit Conversor 📏🔄

A simple and intuitive web application built with Streamlit for converting units across various magnitudes. ✨

## Table of Contents
- [Unit Conversor 📏🔄](#unit-conversor-)
  - [Table of Contents](#table-of-contents)
  - [About](#about)
  - [Features](#features)
  - [How to Run Locally](#how-to-run-locally)
  - [Unit Conversion Data](#unit-conversion-data)
  - [Technologies Used](#technologies-used)
  - [License](#license)
  - [Open to Contributions and Suggestions 🤝](#open-to-contributions-and-suggestions-)

## About
This project provides a user-friendly interface 👋 for performing unit conversions. Whether you need to convert length, mass, volume, pressure, time, energy, power, force, area, or digital storage, this tool makes it easy to get accurate results with customizable precision.

## Features
- **Multiple Magnitudes** 🌍: Supports conversion for various categories like length, mass, volume, pressure, time, energy, power, force, area, and digital storage.
- **Dynamic Unit Selection** ⚙️: Units available for conversion are dynamically loaded based on the selected magnitude.
- **Customizable Precision** ✨: Users can select the desired decimal precision for the conversion result.
- **Interactive Interface** 🚀: Built with Streamlit for a responsive and interactive user experience.

## How to Run Locally
To run this application on your local machine, follow these steps 👇:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/chusk2/unit-conversor.git
    cd unit-conversor
    ```
2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: `venv\Scripts\activate`
    ```
3.  **Install the required dependencies:**
    ```bash
    pip install streamlit
    ```
4.  **Run the Streamlit application:**
    ```bash
    streamlit run app.py
    ```
    The application will open in your default web browser. 🌐

## Unit Conversion Data
The conversion factors for all units are stored in `unit_conversions.json` 📊. This JSON file defines the base units and their conversion ratios, making it easy to extend or modify the supported units.

## Technologies Used
- Python 🐍
- Streamlit 🎈

## License
This project is open-source and available under the MIT License. 📄

## Open to Contributions and Suggestions 🤝
We welcome contributions, issues, and feature requests! Feel free to open an issue or submit a pull request. Your feedback helps make this project better!