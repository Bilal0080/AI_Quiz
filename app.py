import streamlit as st

# ------------------------------
# 50 MCQs (Prompt Eng, Pydantic, Agentic AI)
# ------------------------------
questions = [
    # -------- Prompt Engineering (15 MCQs) --------
    {
        "q": "“You are a Python teacher. Explain decorators in simple words.” → yeh kis technique ka example hai?",
        "options": ["Zero-shot prompting", "Role prompting", "Chain-of-thought", "Few-shot prompting"],
        "answer": "Role prompting"
    },
    {
        "q": "AI ko step-by-step reasoning karwane ke liye kaunsa technique use hota hai?",
        "options": ["Chain-of-Thought", "Zero-shot", "Role prompting", "Few-shot prompting"],
        "answer": "Chain-of-Thought"
    },
    {
        "q": "“Summarize this paragraph in 3 bullet points only.” → kis type ka prompt hai?",
        "options": ["Constraint Prompting", "Few-shot Prompting", "Meta Prompting", "Role Prompting"],
        "answer": "Constraint Prompting"
    },
    {
        "q": "Few-shot prompting ka main use kya hai?",
        "options": ["Model training update karna", "Examples dekar model ko guide karna", "Temperature set karna", "API key dena"],
        "answer": "Examples dekar model ko guide karna"
    },
    {
        "q": "System prompt ka role kya hai?",
        "options": ["User ka question likhna", "Developer ka context define karna", "Model ka size set karna", "Database connect karna"],
        "answer": "Developer ka context define karna"
    },
    {
        "q": "Zero-shot prompting me model ko kya diya jata hai?",
        "options": ["Koi example nahi", "Multiple examples", "Training dataset", "API key"],
        "answer": "Koi example nahi"
    },
    {
        "q": "Meta prompting ka example kya hoga?",
        "options": ["Explain your reasoning before answering", "Translate into French", "Summarize text", "Classify email"],
        "answer": "Explain your reasoning before answering"
    },
    {
        "q": "Agar model ko ek hi example diya jaye to isse kya kehte hain?",
        "options": ["Zero-shot", "One-shot prompting", "Few-shot prompting", "Chain-of-thought"],
        "answer": "One-shot prompting"
    },
    {
        "q": "Chain-of-thought prompts ka benefit kya hai?",
        "options": ["Accuracy improve hoti hai", "Speed zyada hoti hai", "Training cost kam hoti hai", "Memory reset hoti hai"],
        "answer": "Accuracy improve hoti hai"
    },
    {
        "q": "Agar model ko explicitly bola jaye 'Answer in JSON format', to ye kya hai?",
        "options": ["Constraint Prompting", "Role Prompting", "Few-shot", "Zero-shot"],
        "answer": "Constraint Prompting"
    },
    {
        "q": "Role prompting me hum model ko kya assign karte hain?",
        "options": ["Ek role / identity", "Dataset", "Memory", "Agent"],
        "answer": "Ek role / identity"
    },
    {
        "q": "Prompt injection kis tarah ka attack hai?",
        "options": ["Malicious input jo model ke instructions ko change kare", "API key hack karna", "Database injection", "Memory leak"],
        "answer": "Malicious input jo model ke instructions ko change kare"
    },
    {
        "q": "Agar model ko bola jaye 'give answer in 3 steps', ye kaunsa prompt hai?",
        "options": ["Constraint Prompt", "Zero-shot", "Meta Prompt", "Few-shot"],
        "answer": "Constraint Prompt"
    },
    {
        "q": "Prompt engineering ka main goal kya hai?",
        "options": ["Model se behtareen output nikalna", "Model train karna", "Dataset create karna", "API build karna"],
        "answer": "Model se behtareen output nikalna"
    },
    {
        "q": "Agar ek prompt me pehle example aur phir question diya jaye to isse kya kehte hain?",
        "options": ["Few-shot Prompting", "Role Prompting", "Zero-shot Prompting", "Constraint Prompting"],
        "answer": "Few-shot Prompting"
    },

    # -------- Pydantic (15 MCQs) --------
    {
        "q": "Pydantic kis par based hai?",
        "options": ["pydantic-core", "NumPy", "Pandas", "SQLAlchemy"],
        "answer": "pydantic-core"
    },
    {
        "q": "Pydantic ka main kaam kya hai?",
        "options": ["Data validation and parsing", "Database connection", "UI rendering", "File handling"],
        "answer": "Data validation and parsing"
    },
    {
        "q": "EmailStr ka use karne ke liye kya install karna padta hai?",
        "options": ["pip install pydantic[email]", "pip install email", "pip install validator", "pip install core"],
        "answer": "pip install pydantic[email]"
    },
    {
        "q": "Pydantic v2 me `model.json()` ki jagah kya use hota hai?",
        "options": ["model.to_json()", "model.dumps()", "model.export()", "model.stringify()"],
        "answer": "model.to_json()"
    },
    {
        "q": "Optional field declare karne ka sahi tariqa kya hai?",
        "options": ["str | None", "OptionalField", "Union[str]", "Nullable"],
        "answer": "str | None"
    },
    {
        "q": "Agar validation fail ho to Pydantic kaunsa error throw karta hai?",
        "options": ["ValidationError", "TypeError", "ValueError", "AssertionError"],
        "answer": "ValidationError"
    },
    {
        "q": "Pydantic BaseModel ka main feature kya hai?",
        "options": ["Automatic data validation", "Database ORM", "HTML rendering", "Logging"],
        "answer": "Automatic data validation"
    },
    {
        "q": "Default values Pydantic me kaise assign karte hain?",
        "options": ["Field assignment ke time", "Validators ke time", "Decorators ke time", "Config ke time"],
        "answer": "Field assignment ke time"
    },
    {
        "q": "Custom validation ke liye kaunsa decorator use karte hain?",
        "options": ["@validator", "@validate", "@check", "@field"],
        "answer": "@validator"
    },
    {
        "q": "Pydantic kaunse Python feature ka use karta hai type hinting ke liye?",
        "options": ["Annotations", "Decorators", "Metaclasses", "Generators"],
        "answer": "Annotations"
    },
    {
        "q": "Agar ek integer field me string pass kar do to kya hoga?",
        "options": ["Auto-cast karega int me", "Error throw karega", "Ignore karega", "Convert karega float me"],
        "answer": "Auto-cast karega int me"
    },
    {
        "q": "Nested models Pydantic me possible hain?",
        "options": ["Yes", "No", "Only with SQLAlchemy", "Only with JSON"],
        "answer": "Yes"
    },
    {
        "q": "Pydantic v2 me validators kis base pe kaam karte hain?",
        "options": ["Before/After validation", "Only Before", "Only After", "During runtime only"],
        "answer": "Before/After validation"
    },
    {
        "q": "Kaunsa method ek dict return karta hai?",
        "options": ["model.dict()", "model.json()", "model.export()", "model.parse()"],
        "answer": "model.dict()"
    },
    {
        "q": "Kaunsa method ek model ko copy banata hai?",
        "options": ["model.copy()", "model.clone()", "model.duplicate()", "model.replicate()"],
        "answer": "model.copy()"
    },

    # -------- Agentic AI (20 MCQs) --------
    {
        "q": "Agentic AI me 'handoff' ka matlab kya hai?",
        "options": ["Ek agent se dusre agent ko control dena", "Model restart karna", "Dataset change karna", "Memory clear karna"],
        "answer": "Ek agent se dusre agent ko control dena"
    },
    {
        "q": "LangChain me `initialize_agent` ka use kya hai?",
        "options": ["Tools + LLM ko ek agent me combine karna", "Dataset load karna", "Memory clear karna", "API key set karna"],
        "answer": "Tools + LLM ko ek agent me combine karna"
    },
    {
        "q": "ZERO_SHOT_REACT_DESCRIPTION kis kaam ke liye hota hai?",
        "options": ["Reasoning + tools bina examples ke", "Few-shot reasoning", "Memory clear karna", "Dataset preprocess karna"],
        "answer": "Reasoning + tools bina examples ke"
    },
    {
        "q": "Wikipedia + Calculator tool ek agent me diye jayein to agent ka level kya hoga?",
        "options": ["Level-1", "Level-2", "Level-3", "Level-0"],
        "answer": "Level-2"
    },
    {
        "q": "ConversationBufferMemory ka kaam kya hai?",
        "options": ["Conversation store karna", "Database connect karna", "Logs delete karna", "Sirf system messages save karna"],
        "answer": "Conversation store karna"
    },
    {
        "q": "LLM + Tools + Memory + Handoff → yeh kis level ka agent hai?",
        "options": ["Level-3", "Level-2", "Level-1", "Level-0"],
        "answer": "Level-3"
    },
    {
        "q": "AgentType kaunsa hota hai LangChain me?",
        "options": ["ZERO_SHOT_REACT_DESCRIPTION", "ONE_SHOT_PROMPT", "MEMORY_AGENT", "ROLE_AGENT"],
        "answer": "ZERO_SHOT_REACT_DESCRIPTION"
    },
    {
        "q": "Agar ek agent sirf ek tool use karta hai to uska level kya hoga?",
        "options": ["Level-1", "Level-0", "Level-2", "Level-3"],
        "answer": "Level-1"
    },
    {
        "q": "ConversationBufferMemory kis object ka use karta hai?",
        "options": ["chat_memory", "db", "log", "context"],
        "answer": "chat_memory"
    },
    {
        "q": "LangChain ka main use case kya hai?",
        "options": ["LLM apps banana", "Databases banana", "Games banana", "Websites design karna"],
        "answer": "LLM apps banana"
    },
    {
        "q": "Handoff ka fayda kya hai?",
        "options": ["Right agent ko task dena", "Memory clear karna", "Logs banana", "Errors ignore karna"],
        "answer": "Right agent ko task dena"
    },
    {
        "q": "Level-0 agent me kya hota hai?",
        "options": ["Direct LLM call", "Memory", "Multiple tools", "Handoff"],
        "answer": "Direct LLM call"
    },
    {
        "q": "Kaunsa agent sabse powerful hota hai?",
        "options": ["Level-3", "Level-2", "Level-1", "Level-0"],
        "answer": "Level-3"
    },
    {
        "q": "ConversationEntityMemory ka kaam kya hai?",
        "options": ["Entities track karna", "Database save karna", "System logs", "Vector storage"],
        "answer": "Entities track karna"
    },
    {
        "q": "LangChain me agent aur chain me farq kya hai?",
        "options": ["Agent tools choose karta hai, chain fixed steps follow karta hai", "Agent database use karta hai, chain nahi", "Agent faster hai", "Chain offline hai"],
        "answer": "Agent tools choose karta hai, chain fixed steps follow karta hai"
    },
    {
        "q": "LLM agent ko route karne ke liye kya use hota hai?",
        "options": ["Router logic", "SQL query", "JSON parser", "API gateway"],
        "answer": "Router logic"
    },
    {
        "q": "Memory ka use agentic AI me kyun hota hai?",
        "options": ["Context retain karna", "Speed badhana", "Dataset store karna", "API save karna"],
        "answer": "Context retain karna"
    },
    {
        "q": "LangChain tools kis form me diye jate hain?",
        "options": ["Python functions as tools", "SQL queries", "CSV files", "Images"],
        "answer": "Python functions as tools"
    },
    {
        "q": "Ek calculator agent kis type ka tool hoga?",
        "options": ["Math tool", "Search tool", "Memory tool", "Web tool"],
        "answer": "Math tool"
    },
    {
        "q": "Ek Wikipedia agent kis type ka tool hoga?",
        "options": ["Search tool", "Math tool", "Memory tool", "Handoff tool"],
        "answer": "Search tool"
    }
]

# ------------------------------
# Streamlit UI
# ------------------------------
st.title("🤖 AI Exam Prep Quiz (50 MCQs)")
st.write("Topics: Prompt Engineering | Pydantic | Agentic AI")

# Session state for score
if "score" not in st.session_state:
    st.session_state.score = 0
if "q_index" not in st.session_state:
    st.session_state.q_index = 0

# Show question
if st.session_state.q_index < len(questions):
    q = questions[st.session_state.q_index]
    st.subheader(f"Q{st.session_state.q_index+1}: {q['q']}")

    option = st.radio("Select your answer:", q["options"], key=st.session_state.q_index)

    if st.button("Submit Answer"):
        if option == q["answer"]:
            st.success("✅ Correct!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Wrong! Correct Answer: {q['answer']}")
        st.session_state.q_index += 1
        st.rerun()  # Fixed: Changed from st.experimental_rerun() to st.rerun()

else:
    st.success(f"🎉 Quiz Completed! Your Score: {st.session_state.score}/{len(questions)}")
    if st.button("Restart Quiz"):
        st.session_state.score = 0
        st.session_state.q_index = 0
        st.rerun()  # Fixed: Changed from st.run() to st.rerun()