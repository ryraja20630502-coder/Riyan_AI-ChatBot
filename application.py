# Dictionary of important applications on Mac
applications = {
    "safari": "/Applications/Safari.app",
    "terminal": "/Applications/Utilities/Terminal.app",
    "vs code": "/Applications/Visual Studio Code.app",
    "notes": "/Applications/Notes.app",
    "calculator": "/Applications/Calculator.app",
    "mail": "/Applications/Mail.app",
    "spotify": "/Applications/Spotify.app",
    "photos": "/Applications/Photos.app"
}

# Function to access applications
def open_application(app_name):
    path = applications.get(app_name.lower())
    if path:
        subprocess.run(["open", path])
        speak(f"Opening {app_name}")
    else:
        speak(f"Sorry, {app_name} is not in my list of applications.")
        
# Open applications
        for app in applications:
            if f"open {app}" in query:
                open_application(app)
                break
        