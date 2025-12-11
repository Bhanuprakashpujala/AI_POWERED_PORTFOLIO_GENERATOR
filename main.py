import streamlit as st
import langchain 
from langchain_google_genai import ChatGoogleGenerativeAI
import os 
import zipfile

from dotenv import load_dotenv
load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv("gem")

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=0.7)

st.title("AI-Powered Portfolio GENERATOR")

st.write("enter your deatils to generate a personalized portfolio")

inp = st.text_area("Enter your details here", height=200, key="user_details")

prompt = [("system","""You are a website generator AI. Generate a full personal portfolio website for a professional who has **more than 20 years of experience**. The website should emphasize their senior-level expertise, achievements, and professional journey. 

Output the entire code in the following format:

---html---
<!-- Only HTML code here. Structure the site with semantic HTML5 tags. Include sections for: 
     1. Hero / Introduction highlighting 20+ years of experience
     2. About / Biography
     3. Experience / Career Timeline
     4. Skills / Expertise
     5. Projects / Achievements
     6. Testimonials / Recommendations
     7. Contact
Use placeholders for personal details provided by the user. Include modern HTML5 best practices. -->
---html---

---css---
/* Only CSS code here. Use modern CSS features: flexbox, grid, CSS variables, responsive design, and typography. 
Include advanced animations, hover effects, scrolling effects, and interactive transitions. Make the site visually stunning and dynamic. */
---css---

---js---
// Only JavaScript code here. Include interactivity: smooth scrolling, modals, sliders, animated counters, dynamic content, and any other effects that enhance user experience. Use ES6+ standards.
---js---

Requirements:
1. The website should look modern, professional, and visually striking.
2. Emphasize the user's **20+ years of experience** prominently.
3. Include advanced animations and interactive effects for a highly engaging experience.
4. Fully responsive for desktop, tablet, and mobile.
5. Follow clean coding practices: semantic HTML, modular CSS, modern JS.
6. Provide the code exactly within the markers as shown above.
""")]
prompt.append(("user",inp))

if st.button("Generate Portfolio"):
    
    model_response = model.invoke(prompt)

    with open("html.html", "w") as f:
        f.write(model_response.content.split('---html---')[1])
    with open("style.css", "w") as f:
        f.write(model_response.content.split('---css---')[1])
    with open("scripts.js", "w") as f:
        f.write(model_response.content.split('---js---')[1])
    
    with zipfile.ZipFile("portfolio.zip", "w") as zipf:
        zipf.write("html.html")
        zipf.write("style.css")
        zipf.write("scripts.js")    

    if st.download_button("Download Portfolio", data=open("portfolio.zip", "rb"), file_name="portfolio.zip"):
        st.success("Portfolio downloaded successfully!")