from flask import Flask, render_template, request

app = Flask(__name__)

projects =[
{
    "name": "House Price Prediction",
    "skills": ["python", "machine learning", "pandas"],
    "level": "Beginner",
    "category": "Machine Learning",
    "description": "Predict house prices using historical housing data."
},

{
    "name": "Student Performance Prediction",
    "skills": ["python", "machine learning", "data analysis"],
    "level": "Beginner",
    "category": "Machine Learning",
    "description": "Predict student exam performance from academic data."
},

{
    "name": "Customer Churn Prediction",
    "skills": ["python", "machine learning", "pandas"],
    "level": "Intermediate",
    "category": "Machine Learning",
    "description": "Identify customers likely to leave a business."
},

{
    "name": "Loan Approval Prediction",
    "skills": ["python", "machine learning", "data analysis"],
    "level": "Beginner",
    "category": "Machine learning",
    "description": "Preict whether a loan application will be approved based on applicant details."
}, 

{
    "name": "Stock Price Prediction",
    "skills": ["python", "machine learning", "data analysis"],
    "level": "Intermediate",
    "category": "Machine Learning",
    "description": "Predict future stock prices using historical market data."
},

{
    "name": "Sales Forecasting",
    "skills": ["python", "machine learning", "forecasting"],
    "level": "Intermediate",
    "category": "Machine Learning",
    "description": "Forecast future sales trends using past sales data."
},

{
    "name": "Insurance Cost Prediction",
    "skills": ["python", "machine learning", "data analysis"],
    "level": "Beginner",
    "category": "Machine Learning",
    "description": "Estimate insurance charges based on customer information."
},

{
    "name": "Employee Attrition Prediction",
    "skills": ["python", "machine learning", "hr analytics"],
    "level": "Intermediate",
    "category": "Machine Learning",
    "description": "Predict which employees are likely to leave a company."
},

{
    "name": "Credit Risk Analysis",
    "skills": ["python", "machine learning", "finance"],
    "level": "Intermediate",
    "category": "Machine Learning",
    "description": "Assess the risk associated with loan applicants."
},

{
    "name": "Demand Forecasting",
    "skills": ["python", "machine learning", "forecasting"],
    "level": "Intermediate",
    "category": "Machine Learning",
    "description": "Predict future product demand using historical trends."
},

{
    "name": "AI Chatbot",
    "skills": ["python", "nlp", "ai"],
    "level": "Intermediate",
    "category": "Natural Language Processing",
    "description": "Build a chatbot that can answer user queries."
},

{
    "name": "Sentiment Analysis",
    "skills": ["python", "nlp", "machine learning"],
    "level": "Intermediate",
    "category": "Natural Language Processing",
    "description": "Analyze whether text expresses positive or negative sentiment."
},

{
    "name": "Fake News Detection",
    "skills": ["python", "nlp", "machine learning"],
    "level": "Intermediate",
    "category": "Natural Language Processing",
    "description": "Detect misleading or false news articles using NLP."
},

{
    "name": "Resume Screening System",
    "skills": ["python", "nlp", "data analysis"],
    "level": "Intermediate",
    "category": "Natural Language Processing",
    "description": "Automatically screen resumes based on job requirements."
},
{
    "name": "Text Summarizer",
    "skills": ["python", "nlp", "ai"],
    "level": "Intermediate",
    "category": "Natural Language Processing",
    "description": "Generate concise summaries from long text documents."
},
{
    "name": "Face Recognition",
    "skills": ["python", "computer vision", "ai"],
    "level": "Intermediate",
    "category": "Computer Vision",
    "description": "Identify and recognize faces from images or video streams."
},

{
    "name": "Mask Detection",
    "skills": ["python", "computer vision", "deep learning"],
    "level": "Intermediate",
    "category": "Computer Vision",
    "description": "Detect whether a person is wearing a face mask."
},

{
    "name": "Object Detection",
    "skills": ["python", "computer vision", "deep learning"],
    "level": "Advanced",
    "category": "Computer Vision",
    "description": "Detect and locate multiple objects within images."
},

{
    "name": "Image Classification",
    "skills": ["python", "computer vision", "deep learning"],
    "level": "Intermediate",
    "category": "Computer Vision",
    "description": "Classify images into predefined categories."
},

{
    "name": "OCR Text Extraction",
    "skills": ["python", "computer vision", "ocr"],
    "level": "Intermediate",
    "category": "Computer Vision",
    "description": "Extract text from scanned images and documents."
},

{
    "name": "Vehicle Detection",
    "skills": ["python", "computer vision", "deep learning"],
    "level": "Advanced",
    "category": "Computer Vision",
    "description": "Detect and track vehicles in traffic footage."
},

{
    "name": "Traffic Sign Recognition",
    "skills": ["python", "computer vision", "deep learning"],
    "level": "Advanced",
    "category": "Computer Vision",
    "description": "Recognize road signs for autonomous driving applications."
},

{
    "name": "Emotion Detection",
    "skills": ["python", "computer vision", "ai"],
    "level": "Intermediate",
    "category": "Computer Vision",
    "description": "Detect human emotions from facial expressions."
},

{
    "name": "Handwritten Digit Recognition",
    "skills": ["python", "machine learning", "computer vision"],
    "level": "Beginner",
    "category": "Computer Vision",
    "description": "Recognize handwritten digits using image processing."
},

{
    "name": "Plant Disease Detection",
    "skills": ["python", "computer vision", "deep learning"],
    "level": "Advanced",
    "category": "Computer Vision",
    "description": "Identify plant diseases from leaf images."
},
{
    "name": "Movie Recommendation System",
    "skills": ["python", "recommendation", "machine learning"],
    "level": "Intermediate",
    "category": "Recommendation System",
    "description": "Recommend movies based on user interests and ratings."
},

{
    "name": "Book Recommendation System",
    "skills": ["python", "recommendation", "data analysis"],
    "level": "Intermediate",
    "category": "Recommendation System",
    "description": "Suggest books based on reading preferences."
},

{
    "name": "Music Recommendation System",
    "skills": ["python", "recommendation", "machine learning"],
    "level": "Intermediate",
    "category": "Recommendation System",
    "description": "Recommend songs and playlists based on listening habits."
},

{
    "name": "E-Commerce Product Recommendation",
    "skills": ["python", "recommendation", "data analysis"],
    "level": "Advanced",
    "category": "Recommendation System",
    "description": "Suggest products based on browsing and purchase history."
},

{
    "name": "Learning Resource Recommendation",
    "skills": ["python", "recommendation", "ai"],
    "level": "Intermediate",
    "category": "Recommendation System",
    "description": "Recommend courses and learning materials based on skills."
},
{
    "name": "PDF Question Answering Bot",
    "skills": ["python", "llm", "nlp"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Answer questions from uploaded PDF documents."
},

{
    "name": "Document Chatbot",
    "skills": ["python", "llm", "rag"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Chat with documents using retrieval augmented generation."
},

{
    "name": "AI Study Assistant",
    "skills": ["python", "llm", "nlp"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Provide study support and answer academic questions."
},

{
    "name": "Research Paper Summarizer",
    "skills": ["python", "nlp", "llm"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Generate concise summaries of research papers."
},

{
    "name": "Meeting Notes Generator",
    "skills": ["python", "nlp", "llm"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Convert meeting transcripts into structured notes."
},

{
    "name": "AI Email Generator",
    "skills": ["python", "llm", "nlp"],
    "level": "Intermediate",
    "category": "Generative AI",
    "description": "Generate professional emails from user prompts."
},

{
    "name": "Blog Content Generator",
    "skills": ["python", "llm", "content generation"],
    "level": "Intermediate",
    "category": "Generative AI",
    "description": "Generate blog articles from keywords and topics."
},

{
    "name": "Code Assistant",
    "skills": ["python", "llm", "programming"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Assist developers with code generation and explanations."
},

{
    "name": "AI Interview Preparation Bot",
    "skills": ["python", "llm", "nlp"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Generate interview questions and feedback."
},

{
    "name": "Personalized Learning Assistant",
    "skills": ["python", "llm", "recommendation"],
    "level": "Advanced",
    "category": "Generative AI",
    "description": "Recommend and explain learning resources."
},
{
    "name": "Sales Dashboard",
    "skills": ["python", "data analysis", "visualization"],
    "level": "Beginner",
    "category": "Data Science & Analytics",
    "description": "Create dashboards to monitor sales performance."
},

{
    "name": "Customer Segmentation",
    "skills": ["python", "machine learning", "clustering"],
    "level": "Intermediate",
    "category": "Data Science & Analytics",
    "description": "Group customers based on purchasing behavior."
},

{
    "name": "Business Analytics Dashboard",
    "skills": ["python", "data analysis", "visualization"],
    "level": "Intermediate",
    "category": "Data Science & Analytics",
    "description": "Analyze business KPIs and trends."
},

{
    "name": "Marketing Campaign Analysis",
    "skills": ["python", "data analysis", "statistics"],
    "level": "Intermediate",
    "category": "Data Science & Analytics",
    "description": "Evaluate marketing campaign effectiveness."
},

{
    "name": "Data Visualization Assistant",
    "skills": ["python", "visualization", "data analysis"],
    "level": "Beginner",
    "category": "Data Science & Analytics",
    "description": "Generate charts and visual insights from datasets."
},
{
    "name": "Image Caption Generator",
    "skills": ["python", "deep learning", "computer vision"],
    "level": "Advanced",
    "category": "Deep Learning",
    "description": "Generate captions for images automatically."
},

{
    "name": "Sign Language Recognition",
    "skills": ["python", "deep learning", "computer vision"],
    "level": "Advanced",
    "category": "Deep Learning",
    "description": "Recognize sign language gestures using AI."
},

{
    "name": "Neural Style Transfer",
    "skills": ["python", "deep learning", "computer vision"],
    "level": "Advanced",
    "category": "Deep Learning",
    "description": "Apply artistic styles to images using neural networks."
},

{
    "name": "Medical Image Analysis",
    "skills": ["python", "deep learning", "computer vision"],
    "level": "Advanced",
    "category": "Deep Learning",
    "description": "Analyze medical scans for disease detection."
},

{
    "name": "Deepfake Detection",
    "skills": ["python", "deep learning", "computer vision"],
    "level": "Advanced",
    "category": "Deep Learning",
    "description": "Detect manipulated and AI-generated videos."
}
]
@app.route("/", methods=["GET", "POST"])
def home():

    recommendations = []

    if request.method == "POST":

        user_skills = [
            skill.strip().lower()
            for skill in request.form["skills"].split(",")
        ]

        for project in projects:

            score = 0
            

            for skill in project["skills"]:

                if skill.lower() in user_skills:
                    score += 1

            max_score = len(project["skills"])
            match_percentage = int(
                (score/max_score)* 100)
            if score > 0:

                recommendations.append(
                    (project, score, match_percentage)
            )
        
           
            
        recommendations.sort(
            key=lambda x: x[1],
            reverse=True
        )
        recommendations= recommendations[:3]
    return render_template(
        "index.html",
        recommendations=recommendations,
        total_projects=len(projects)
    )

if __name__ == "__main__":
    app.run(debug=True)