import os
from google import genai

def clean_and_analyze_data():
    client=genai.Client()
    try:
        with open("input_data.csv", "r") as file:
            raw_csv_content= file.read()
    except FileNotFoundError:
        print('Error: input_data.csv file not found.')
        return
    print("Sending data to Gemini API for processing...")
    prompt = f"""
    You are an expert data engineer and analyst. I am providing you with a raw, messy CSV string.
    
    Tasks:
    1. Clean the data. Fix missing entries where possible, standardize data styles (e.g., product names should be consistent case, dates formatted universally as YYYY-MM-DD), and strip unwanted spaces.
    2. Output ONLY the clean CSV format inside a block clearly marked as [START_CSV] and [END_CSV]. Do not put markdown table formats here.
    3. Below the CSV block, provide a brief, high-level analysis summarizing any visible sales trends or anomalies.
    
    Here is the messy CSV:
    {raw_csv_content}
    """
    response=client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    result_text=response.text
    try:
        if "[START_CSV]" in result_text and "[END_CSV]" in result_text:
            clean_csv= result_text.split("[START_CSV]")[1].split("[END_CSV]")[0].strip()
            analysis_report= result_text.split("[END_CSV]")[1].strip()
            with open("clean_data.csv","w") as f:
                f.write(clean_csv)
            print("Successfully saved cleaned data to 'clean_data.csv'!")
            with open("analysis_report.txt", "w") as f:
                f.write(analysis_report)
            print("Successfully saved insights summary to 'analysis_report.txt'!")
        else:
            print("Processing complete, but tags were missed. Raw output:")
            print(result_text)

    except Exception as e:
        print(f"An error occurred while parsing the AI response: {e}")

if __name__ =="__main__":
    clean_and_analyze_data()

