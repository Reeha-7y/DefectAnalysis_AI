import streamlit as st
from dotenv import load_dotenv
load_dotenv()
import google.generativeai as genai
from PIL import Image



st.set_page_config('DEFECT AI',page_icon = '🤖' , layout = 'wide')

st.title("AI POWERED DEFECT ANALYZER 🤖🧠🇦🇮👾")
st.header(":blue[Prototype of automated structural defect analyzer using AI] 🎯")
st.subheader(f" :red[AI powered structural defect analysis using Streamlit that allows users to upload the image of any structural defects and to get suggestions and recommendations for repair and rebuilt]🚀")


with st.expander(' ➤ About the app:'):
    st.markdown(f'''This app helps to detect the defects like cracks, misalignments etc and provide
                - **Defect Detection**
                - **Recommendation**
                - **Suggestions for improvements** ''')
import os

key = os.getenv('GOOGLE_API_KEY')

genai.configure(api_key = key)

input_image = st.file_uploader('Upload your file here ➤ ' , 
                 type = ['png' , 'jpeg' , 'jpg'])

img = ''

if input_image:
    
    img = Image.open(input_image).convert('RGB')
    st.image(img , caption = 'Upload Succesfully ✅ ')
    
    
prompt = f'''You are an quality engineer and civil engineer . You need to
analyze the input image and provide necessary details for the below given questions
in bullet points (max 3 points for each questions)

1. Identify the type of structural defect in the given image like cracks,bends,misalignment etc.
2. Define the structure from which you think the cracks are generated.
3. What does the texture of the crack look like.
4. Identify if there are only cracks or there are any misalignment present in the given image.
5. What should be the opinions constructed based on the cracks.
6. What might be the causes of cracks.
7. What is the remedies taken to avoid such damage.
8. What is the severity level of defect as minor , moderate , major.
9. Estimate the time taken to repair the damage.
10.Say whether we can repair the defect or not? If yes provide the suggestions.'''

model = genai.GenerativeModel('gemini-2.5-flash-lite')

def generate_result(prompt , img):
    result = model.generate_content(f'''Using given {prompt}
                           and given image {img}
                           analyze the image and give the
                           results as per the given prompt''')  
    return result.text
submit = st.button('Analyze the image 🎯')

if submit:
    with st.spinner('Results Loading..... 📩'):
        response = generate_result(prompt , img)
        
        st.markdown('## :green[Results]')
        st.write(response)
        