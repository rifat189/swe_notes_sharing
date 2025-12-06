# 📝 NoteShare - Student Notes Hub

A simple, modern web application for sharing short notes without requiring login.

## Features

✨ **Easy to Use** - No authentication required  
📝 **Quick Notes** - Add notes up to 300 characters  
🎨 **Modern UI** - Beautiful gradient design with smooth animations  
🗑️ **Delete Notes** - Remove notes easily  
📱 **Responsive** - Works on desktop and mobile devices

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Storage**: In-memory (Singleton Pattern)

## Installation

### Prerequisites

- Python 3.7+
- pip

### Setup

1. Clone the repository:

```bash
git clone https://github.com/rifat189/note_sharing_swe.git
cd note_sharing_swe
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and navigate to:

```
http://localhost:5000
```

## Project Structure

```
note_sharing_swe/
├── app.py                 # Flask application
├── repository.py          # Note repository (Singleton)
├── static/
│   └── style.css         # Stylesheet
├── templates/
│   └── index.html        # HTML template
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── .gitignore           # Git ignore file
```

## API Endpoints

- `GET /` - Serve the main page
- `GET /api/notes` - Get all notes
- `POST /api/notes` - Add a new note
- `DELETE /api/notes/<id>` - Delete a note by ID

## Example Usage

### Add a Note

```bash
curl -X POST http://localhost:5000/api/notes \
  -H "Content-Type: application/json" \
  -d '{"text": "My first note"}'
```

### Get All Notes

```bash
curl http://localhost:5000/api/notes
```

### Delete a Note

```bash
curl -X DELETE http://localhost:5000/api/notes/1
```

## Limitations

- Notes are stored in memory and will be lost on server restart
- Maximum note length: 300 characters
- No user authentication

## Future Enhancements

- 💾 Database integration (SQLite/PostgreSQL)
- 👤 User authentication
- 🏷️ Tags/Categories
- 🔍 Search functionality
- 📊 Note analytics

## License

MIT License - feel free to use this project for any purpose.

## Author

Created for CSE 3106 SE Lab by **Rifat189**

---

Made with ❤️
