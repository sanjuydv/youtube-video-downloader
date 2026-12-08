from modules.transcript_extractor import extract_transcript
from modules.ai_summarizer import generate_summary
from modules.pdf_generator import generate_pdf

# Step 1 Enter Yutube URL
video_url = input("Enter Yutube video URL: ")

try:

    # Step 2 : Extract Transcript
    print("\nExtracting transcript...")

    video_data =extract_transcript(video_url)

    print("Video Title :", video_data["title"])
    print("Transcript extracted succesfully")

    # Step 3: Generate AI summary.

    print("\n generating AI summary using Ollama...") 

    summary =generate_summary(
        video_data["transcript"],
        video_data["title"]
    )

    print("\nSHORT SUMMARY")
    print(summary["Short_summary :"])

    print("\nDETAILED SUMMARY")
    print(summary["detailed_summary :"])

    # Step 4: Generate PDF. 
    print("\n Generating PDF... ")
    pdf_file = generate_pdf(summary) 

    print("\n PDF generated successfully!")
    print("PDF location ",pdf_file )

except  Exception as error:
    print("\nERROR:", error)
    


    
