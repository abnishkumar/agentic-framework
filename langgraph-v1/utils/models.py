# load environment variables
from dotenv import load_dotenv
import os
load_dotenv()
api_key=os.getenv('GEMINI_API_KEY')

from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI, HarmBlockThreshold, HarmCategory

model= ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-lite",
            google_api_key=api_key,
            safety_settings={
                HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
            }, temperature=0
        )