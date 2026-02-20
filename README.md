# Malaria Location System - Questionnaire

A professional, responsive Flask web application for collecting strategic requirements through an interactive questionnaire.

## Features

- **Modern Design**: Clean, professional interface with minimal styling
- **Responsive Layout**: Works seamlessly on desktop, tablet, and mobile devices
- **Interactive Purpose Buttons**: Click to expand/collapse purpose explanations
- **Organized Categories**: Questions organized by strategic themes
- **Accessibility**: Semantic HTML and keyboard-friendly navigation

## Project Structure

```
Malaria_loc/
├── app.py                 # Flask main application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── app/
    ├── templates/
    │   └── index.html    # Main questionnaire HTML
    └── static/
        ├── css/
        │   └── style.css # Styling
        └── js/
            └── script.js # Interactivity
```

## Installation & Setup

1. **Clone or navigate to the project directory**:

   ```bash
   cd d:\Frank\erwartem\SOD\Malaria_loc
   ```

2. **Create a Python virtual environment** (optional but recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:

   ```bash
   python app.py
   ```

5. **Access the application**:
   Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

## Usage

- **View Questions**: Browse through the organized questionnaire categories
- **Reveal Purpose**: Click the "Purpose" button on any question to see its purpose
- **Hide Purpose**: Click "Hide Purpose" to collapse the explanation
- **Responsive**: The interface automatically adapts to your screen size

## Customization

### To modify questions:

Edit [app/templates/index.html](app/templates/index.html) and update question text or purposes.

### To change styling:

Edit [app/static/css/style.css](app/static/css/style.css). The CSS uses CSS variables at the top for easy customization:

- `--primary-color`: Main text and headings
- `--accent-color`: Buttons and highlights
- `--background-color`: Page background

## Technical Details

- **Framework**: Flask 2.3.3
- **Frontend**: HTML5, CSS3, vanilla JavaScript
- **No additional dependencies**: Minimal setup required
- **Mobile-First**: Responsive breakpoints at 768px and 480px

## Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

© 2026 Malaria Location System. All rights reserved.
