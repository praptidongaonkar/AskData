# import google.generativeai as genai

# def generate_sql(question: str, schema: str) -> str:
#     genai.configure(api_key='AIzaSyAiJAmnAiF815MvsWZcheLTqIYSw49COR4')

#     model = genai.GenerativeModel('gemini-1.5-flash')
#     prompt = f"""
#     Given this database schema:
#     {schema}

#     Convert this question to SQL:
#     {question}

#     Return ONLY the SQL query without any explanation. 
#     If working with a CSV or Excel file, use table name as 'df'.
#     If working with a MySQL database, use the actual table name from the schema.
#     """

#     response = model.generate_content(prompt)
#     return response.text.strip()

import google.generativeai as genai

def generate_sql(question: str, schema: str) -> str:
    genai.configure(api_key='AIzaSyAiJAmnAiF815MvsWZcheLTqIYSw49COR4')

    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"""
You are an expert SQL query generator.

Given the following database schema:
{schema}

Translate the following natural language question into an equivalent SQL query:
"{question}"

Requirements:
- Use the actual table and column names as defined in the schema.
- If the data source is a CSV or Excel file, assume the table is named 'df'.
- Do not include any explanations, comments, or additional text.
- Output only the raw SQL query.

SQL Query:
"""

    response = model.generate_content(prompt)
    return response.text.strip()
