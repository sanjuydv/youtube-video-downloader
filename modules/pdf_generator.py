"""

pdf_generator.py

Create a PDF document for AI-generated video summaries.

""" 
# Used for creating folders, joining file paths
import os
# Used for stripping illegal filename characters 
import re
# gets the current date and time to stamp when the PDF was genrated. 
from datetime import datetime
# Converts the special characters (&, <,>) into XML-safe entities (&amp, &lt, &GT). 
# Because Reportlab's Paragraph parses text as XML/HTML, unescaped & or < 
# characters in the video title or transcript will crash the PDF builder. 
from xml.sax.saxutils import escape

# ImportS styling constantS - predefined colors, center alignment, A4 page dimensions, and millimeter measurement units. 
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle)

from reportlab.lib.units import mm

# Imports report labs high-level layout building Blocks
from reportlab.platypus import (
    SimpleDocTemplate, # Manages the overall PDF page layout and margins. 
    Paragraph, # Renders styled blocks of text that automatically wrap across the lineS.
    Spacer,# adds blank vertical space between the elements (imported, through unused here). 
    ListFlowable,# Renders bulleted or numbered lists
    ListItem
)

# Defines the funtions accepting the summary dictionary and target directory
def  generate_pdf(summary_data,output_folder="summaries"):
    """

    Generates a PDF containing video learning notes.

    Returns:

    Full path of the generated PDF.

    """ 

    # Creates the summaries folder if it doesn't already exist 
    # (exist_ok=True prevents any error if is is already there)
    os.makedirs(output_folder,exist_ok=True)

    # Safely pulls the video title from  summary_data, 
    # falling back to a default string if missing. 
    video_title= summary_data.get(
        "video_title"," YouTube video"
    )

    # Create a Save PDF File 
    # Removes characters forbidden in Windows OS
    safe_title =re.sub(
        r'[<>:"/\\|?*]',
        "",
        video_title
    )

    # Trims whitespace,caps the filename length  at 80 characters 
    # and provides a fallback if the title was nothing but special characters.
    safe_title =safe_title.strip()[:80] or "Yutube Video"

    #  Combines the folder path and the file name cleanly. Example: summarize/my video_summary.PDF.  
    pdf_path = os.path.join(
        output_folder,
        safe_title +"_Summary.pdf"

    )

    # Notes, report lab, lab baseline time sheet, like a title, 
    # heading to what, body text, etc. 
    styles =getSampleStyleSheet()

    
    title_style =ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=20,
        alignment=TA_CENTER,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.darkblue,
        spaceBefore=12,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "CustomBody",
        parent=styles["BodyText"],
        fontSize=10,
        leading=16,
        spaceAfter=8
    )

    # Initializes the PDF on an A4 canvas with 20 mm. 
    # (2cm) margin on all four sides. 
    document =SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=20*mm,
        leftMargin=20*mm,
        topMargin=20*mm,
        bottomMargin=20*mm
    )

    # Initialize the story list. 
    # I found ReportLab builds a PDF sequentially by stacking elements into this list from top to bottom. 
    story =[]

    # Document title 
    story.append(
        Paragraph(
            escape(video_title) + "- Learning notes ",
            title_style 
        )
    )

    story.append(
        Paragraph(
            "Generated on: " + datetime.now().strftime(
                "%d-%m-%Y %H:%M" 
            ),
            body_style 
        )
    )

    # Short Summary 
    story.append(
        Paragraph("1. Short Summary",heading_style)
    )

    story.append(
        Paragraph(
            escape(summary_data["short_summary"].replace("\n","<br/>" )
        ),
        body_style
    )
        ) 

    # Detailed summary 
    story.append(
        Paragraph("2 Detailed Summary", heading_style)
    )

    story.append(
        Paragraph(
            escape(summary_data["detailed_summary"]).replace("\n","<br/>"),
            body_style
        )
    )

    # Key takeaways 
    story.append(
        Paragraph("3.key takeaways", heading_style) 
    )

    # Fetches the list of takeaway stalls.     
    takeaways = summary_data.get("key_takeaways",[])

    if takeaways:
        items =[
            ListItem(Paragraph(escape(str(item)),body_style))
            for item in takeaways
           ] 
        #  Wraps each takeaway string inside a paragraph and listitem. 

        # Renders those items as a bulleted list
        story.append(
            ListFlowable(items,bulletType="bullet")
        )

    # Learning points 

    story.append(
        Paragraph("4. Learning Points",heading_style)
    )

    learning_points =summary_data.get(
        "learning_points",[]
    )

    if learning_points:
        items = [
            ListItem(Paragraph(escape(str(item)),body_style))
            for item in learning_points
        ]

        story.append(
            ListFlowable(items,bulletType="bullet")
        )

    document.build(story)

    return os.path.abspath(pdf_path)