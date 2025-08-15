from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Create a new presentation
prs = Presentation()

# Function to add slide with title & bullet points
def add_slide(title, points):
    slide_layout = prs.slide_layouts[1]  # Title and Content
    slide = prs.slides.add_slide(slide_layout)

    # Title
    title_placeholder = slide.shapes.title
    title_placeholder.text = title

    # Content
    content = slide.placeholders[1]
    for point in points:
        p = content.text_frame.add_paragraph()
        p.text = point
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(80, 80, 80)
        p.alignment = PP_ALIGN.LEFT

# Slide 1 - Title
slide_layout = prs.slide_layouts[0]  # Title Slide
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Personal To-Do List Application"
slide.placeholders[1].text = "Project Documentation\nCreated with Python"

# Slide 2 - Objective
add_slide("Objective", [
    "Create a To-Do List Application for managing tasks efficiently.",
    "Allow adding, viewing, marking complete, and deleting tasks.",
    "Store tasks in a JSON file for persistence."
])

# Slide 3 - Features
add_slide("Features", [
    "Add tasks with title, description, and category.",
    "View all tasks in a list format.",
    "Mark tasks as completed.",
    "Delete tasks.",
    "Persistent storage in JSON file."
])

# Slide 4 - Project Structure
add_slide("Project Structure", [
    "/todo_app",
    "  ├── todo.py         # Main application",
    "  ├── tasks.json      # Stores tasks",
    "  └── README.md       # Documentation"
])

# Slide 5 - Technology Used
add_slide("Technology Used", [
    "Python 3.x",
    "JSON for data storage",
    "Command-line interface"
])

# Slide 6 - Future Improvements
add_slide("Future Improvements", [
    "Add a graphical user interface (GUI).",
    "Implement user authentication.",
    "Add task priority levels.",
    "Enable cloud sync for multi-device access."
])

# Save the presentation
prs.save("todo_app_presentation.pptx")

print("PPT created successfully: todo_app_presentation.pptx")
