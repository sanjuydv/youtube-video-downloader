"""
ai_summarizer.py

uses Ollama and the Llama 3.2 to generate the video summaries

""" 

import json 
# Converts a Python dictionary into the JSON strings 
# (bracket to send to Ollama) and parses JSON responses back to the Python dictionary. 
import urllib.request
# Built-in Python module used to make HTTP requests to your local Ollama server 
# without needing extra packages like `requests` 
import urllib.error

# The local endpoint where Ollama listens for the prompt.
OLLAMA_API_URL="http://localhost:11434/api/generate"
MODEL_NAME ='llama3.2:latest'
# Specifies which installed Ollama model to run. 

# This helper function sends a single text prompt to Ollama 
# and returns the AI's plain text response. 
def ask_ollama(prompt):
    """
        Send prompt to the local Ollama API

    """
    # Builds the request body. 
    payload ={
                "model" :MODEL_NAME,
                "prompt": prompt,
                "stream":False
                # `stream = False` tells Ollama to wait until 
                # the entire process is finished before sending it back in one piece. 
             }

    # Serializes the dictionary into a JSON string 
    # and encodes it into raw bytes for network transmission. 
    data = json.dumps(payload).encode("utf-8")

    # Constructs an HTTP POST request with a 
    # "Content-Type": "application/json" header. 
    request =urllib.request.Request(
        OLLAMA_API_URL,
        data=data,
        headers ={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        # Send the request 
        # and wait up to 300 seconds (5 minutes) 
        # for Llama 3.2 to finish generating. 
        with urllib.request.urlopen(
            request,timeout=300
        ) as response:
            # Reads the response bytes, decodes them to the text, 
            # and parses the JSON returned by Ollama. 
            result =json.loads(
                response.read().decode("utf-8")
            )

            # Extract the generated text from the Ollama's "response"
            # field and trims extra whitespace. 
            return result.get("response","").strip()

    # Catches the connection failures (example: if ulama is not open/running) 
    # and raises a user-friendly runtime error. 
    except urllib.error.URLError as error:
        raise  RuntimeError(
            "Cannot connect to Ollama. "
            "Please check whether Ollama is running." 
        ) from error


# This function breaks a long transcript into chunks, 
# summarizes each chunk, and combines them into a 
# structured JSON study guide. 
def  generate_summary(transcript,video_title="YouTube Video"):
    """
    Generate short and the detailed summaries,
    Key takeaways and learning points.

    Return a dictionary.

    """ 
    # Rejects empty transcript immediately. 
    if not transcript or not transcript.strip():
        raise ValueError("Transcript cannot be empty.")

    # Split the long transcript into manageable pieces. 
    # Sets a limit of 10,000 characters per chunk, 
    # so a long video doesn't exceed Llama's 3.2 context. 
    chunk_size = 10000

    chunks =[
        transcript[index : index+chunk_size]
        for index in range(0, len(transcript), chunk_size)

    ]
    # Stores the summary notes generated for each section. 
    chunk_notes=[]

    # Summarize each transcript section. 
    # Loops  through every chunk,numbering then stating at 1.
    for index,chunk in enumerate(chunks,start=1):

        # Instructs Llama 3.2 to act as teacher and extract key 
        # concepts/examples from that specific chunk.
        prompt =f"""
                Act as an expert teacher.
                Summarize the section of the YouTube video in simple English.
                Identify the important concepts and examples.

                Section {index}: 
                {chunk}
 
            """
        # Sends each chunk to the Ollama and saves the resulting notes. 
        notes = ask_ollama(prompt)
        chunk_notes.append(notes)

    # Merges all seciton notes into once conbined text block
    combined_notes = "\n\n".join(chunk_notes)

    # Generate final learning summary
    # Ask Llama  3.2 to synthesize combined_notes into a 
    # strict JSON schema containing short_summary, detailed_ summary, 
    # key takeaways, and learning notes. 
    # (Note: Double curly braces {{ and }} are used 
    # to escape literal braces inside a Python f-string )

    final_prompt = f"""
        Act as an expert teacher.
        Prepare the learning notes for the following video content.
        Video title : {video_title}
        Use simple English suitable for the beginners.
        Return only the valid JSON using this structure. 
        {{
            "short_summary": "A short summary", 
            "detailed_summary": "A detailed Explanation",
            "key_takeaways": [
                "Important point 1",
                "Important point 2"
            ],
            "learning_points": [
                "learning points 1",
                "learning points 2"
            ]
        }}
    
        Make the summary useful for future learning

        Video notes:
        {combined_notes}
        """

    response = ask_ollama(final_prompt)

    try:
        # Extract JSON if the model adds extra text. 
        # Finds the first { and the last } in the response. 
        # This safety strips out the conversational filter 
        # if the model writes 
        # something like "here is your JSON:" before the actual object. 
        start =response.find("{")
        end = response.rfind("}")+1

        # Raises a `ValueError` if no JSON braces were found at all. 
        if start == -1 or end ==0:
            raise ValueError("JSON not found.")

        # Parses the extracted JSON substring into a Python dictionary. 
        summary_data = json.loads(response[start:end])

    # Catches the malformed JSON from the model and raises the clean runtime error. 
    except(json.JSONDecodeError,ValueError):
         raise RuntimeError(
             "Llama returned an invalid summary format. " 
         "Please try again."
         )

    # List the keys that must exist in the dictionary. 
    required_fields = [
        "short_summary",
        "detailed_summary",
        "key_takeaways",
        "learning_points"
    ]

    # Loops through each required field 
    # and raises an error if the model omitted any of them. 
    for field in required_fields: 
        if field not in summary_data:
            raise RuntimeError(
                f"Summary is missing the field : {field} "
            )

    # Attaches the video title to the final dictionary. 
    summary_data["video_title"] =video_title

    # Returns the completed dictionary to your app. 
    return summary_data






    

