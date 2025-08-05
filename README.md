# CSV Toolkit

A Python-based GUI application for working with CSV files. Features include file preview, delimiter selection, and file splitting capabilities.

## Features

- **File Preview**: View the first 5 lines of CSV files
- **Delimiter Selection**: Support for common delimiters (comma, semicolon, tab, pipe, space) and custom delimiters
- **File Splitting**: Split large CSV files into multiple smaller parts
- **User-friendly Interface**: Clean and intuitive GUI built with tkinter

## Requirements

- Python 3.6+
- pandas
- tkinter (usually comes with Python)

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install pandas
```

## Usage

Run the application:

```bash
python main.py
```

## Building Executable with PyInstaller

To create a standalone executable (.exe) file:

### 1. Install PyInstaller

```bash
pip install pyinstaller
```

### 2. Build the Executable

#### Basic build (single file):
```bash
pyinstaller --onefile --windowed main.py
```

#### Build with icon (if you have an icon file):
```bash
pyinstaller --onefile --windowed --icon=icon.ico main.py
```

#### Build with additional options for better compatibility:
```bash
pyinstaller --onefile --windowed --name="CSV-Toolkit" --add-data "*.py;." main.py
```

### 3. Find Your Executable

After building, the executable will be located in the `dist/` folder:
- `dist/main.exe` (or `dist/CSV-Toolkit.exe` if you used the --name option)

### PyInstaller Options Explained

- `--onefile`: Creates a single executable file
- `--windowed`: Prevents console window from appearing (Windows)
- `--icon=icon.ico`: Adds a custom icon to the executable
- `--name="CSV-Toolkit"`: Sets a custom name for the executable
- `--add-data`: Includes additional files in the executable

### Alternative: Build as Directory (Faster Startup)

If you prefer faster startup times over a single file:

```bash
pyinstaller --windowed main.py
```

This creates a `dist/main/` directory containing the executable and all dependencies.

## Troubleshooting

### Common Issues:

1. **Missing dependencies**: Ensure all required packages are installed
2. **Large executable size**: This is normal for PyInstaller builds as they include Python runtime
3. **Antivirus warnings**: Some antivirus software may flag PyInstaller executables - this is a false positive

### If the executable doesn't work:

1. Try building without `--windowed` to see error messages
2. Ensure all file paths in the code use proper separators for your OS
3. Test the Python script directly first to ensure it works

## File Structure

```
csv-toolkit/
├── main.py        # Application entry point
├── ui.py          # Main application file
├── README.md      # This file
└── requirements.txt # Dependencies
```

## License

This project is open source and available under the MIT License.