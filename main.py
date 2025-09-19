import streamlit as st
import random

# Set page config
st.set_page_config(
    page_title="AI Mastery Quiz",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #0D47A1;
        text-align: center;
        margin-bottom: 2rem;
    }
    .question-container {
        background-color: #E3F2FD;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
    }
    .score-display {
        font-size: 1.2rem;
        font-weight: bold;
        color: #1565C0;
    }
    .stButton button {
        background-color: #1E88E5;
        color: white;
        font-weight: bold;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }
    .category-tag {
        background-color: #0D47A1;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.8rem;
        display: inline-block;
        margin-bottom: 0.5rem;
    }
    .correct-answer {
        color: #2E7D32;
        font-weight: bold;
    }
    .wrong-answer {
        color: #C62828;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------
# 100 MCQs across 5 themes
# ------------------------------
themes = {
    "Prompt Engineering": [
        {
            "q": "What is the primary purpose of 'role prompting' in AI interactions?",
            "options": ["To assign administrative privileges", "To define a specific persona for the AI to adopt", "To change the AI's underlying model", "To increase response speed"],
            "answer": "To define a specific persona for the AI to adopt"
        },
        {
            "q": "Which technique is most effective for complex problem-solving with AI?",
            "options": ["Zero-shot prompting", "Chain-of-Thought prompting", "Role prompting", "Single-word queries"],
            "answer": "Chain-of-Thought prompting"
        },
        {
            "q": "What does 'few-shot prompting' involve?",
            "options": ["Using minimal computational resources", "Providing several examples to guide the AI's response", "Asking the AI to respond quickly", "Using the smallest possible model"],
            "answer": "Providing several examples to guide the AI's response"
        },
        {
            "q": "Which prompt would best utilize constraint prompting?",
            "options": ["Explain quantum computing", "List three advantages of renewable energy in bullet points", "Tell me a story", "What is the capital of France?"],
            "answer": "List three advantages of renewable energy in bullet points"
        },
        {
            "q": "What is the main advantage of meta prompting?",
            "options": ["It makes the AI respond faster", "It forces the AI to explain its reasoning process", "It reduces computational costs", "It works with smaller models"],
            "answer": "It forces the AI to explain its reasoning process"
        },
        {
            "q": "Which technique would be most appropriate for a creative writing task?",
            "options": ["Strict constraint prompting", "Highly technical language", "Role prompting as a novelist", "Zero-shot prompting without context"],
            "answer": "Role prompting as a novelist"
        },
        {
            "q": "What is a key benefit of using system prompts?",
            "options": ["They allow developers to set context and guidelines", "They make the AI respond in different languages", "They increase the model's parameter count", "They enable image processing"],
            "answer": "They allow developers to set context and guidelines"
        },
        {
            "q": "How does 'temperature' setting affect AI responses?",
            "options": ["It controls the randomness/creativity of outputs", "It determines response speed", "It affects the model's memory usage", "It changes the language of response"],
            "answer": "It controls the randomness/creativity of outputs"
        },
        {
            "q": "What is 'prompt injection'?",
            "options": ["A method to speed up AI responses", "A technique to make prompts more effective", "A security vulnerability where malicious inputs override original instructions", "A way to compress prompt size"],
            "answer": "A security vulnerability where malicious inputs override original instructions"
        },
        {
            "q": "Which approach would work best for a factual, concise response?",
            "options": ["Open-ended creative prompting", "Low temperature setting with clear constraints", "High temperature with role playing", "Complex chain-of-thought prompting"],
            "answer": "Low temperature setting with clear constraints"
        },
        {
            "q": "What does 'one-shot prompting' refer to?",
            "options": ["Extremely fast response time", "Using a single example to guide the AI", "Asking only one question per session", "Using the smallest available model"],
            "answer": "Using a single example to guide the AI"
        },
        {
            "q": "Which technique helps prevent AI hallucination?",
            "options": ["Asking the same question multiple times", "Using constraint prompting and asking for sources", "Using high temperature settings", "Employing role prompting without context"],
            "answer": "Using constraint prompting and asking for sources"
        },
        {
            "q": "What is the primary purpose of a 'stop sequence' in prompting?",
            "options": ["To limit response length", "To make the AI stop processing", "To improve response accuracy", "To reduce computational requirements"],
            "answer": "To limit response length"
        },
        {
            "q": "How can 'persona patterning' improve AI interactions?",
            "options": ["By making the AI respond in different accents", "By creating consistent character behavior across interactions", "By increasing response speed", "By reducing memory usage"],
            "answer": "By creating consistent character behavior across interactions"
        },
        {
            "q": "What is the key difference between 'instruction prompting' and 'question prompting'?",
            "options": ["Instruction prompting is for commands, question prompting is for queries", "Instruction prompting works only with small models", "Question prompting is always more effective", "There is no significant difference"],
            "answer": "Instruction prompting is for commands, question prompting is for queries"
        },
        {
            "q": "Which technique would be most useful for debugging code with AI?",
            "options": ["Role prompting as a novelist", "Chain-of-Thought with step-by-step analysis", "High temperature setting", "Zero-shot prompting without context"],
            "answer": "Chain-of-Thought with step-by-step analysis"
        },
        {
            "q": "What does 'top-p sampling' (nucleus sampling) control in AI responses?",
            "options": ["The diversity of vocabulary used", "The response speed", "The model's memory allocation", "The number of examples needed"],
            "answer": "The diversity of vocabulary used"
        },
        {
            "q": "How can 'context window' limitation be mitigated in long conversations?",
            "options": ["By using summarization techniques", "By speaking louder to the AI", "By using multiple models simultaneously", "By restarting the conversation frequently"],
            "answer": "By using summarization techniques"
        },
        {
            "q": "What is the benefit of 'multi-turn prompting'?",
            "options": ["It allows for more complex, contextual conversations", "It makes the AI respond faster", "It reduces API costs", "It works with smaller models"],
            "answer": "It allows for more complex, contextual conversations"
        },
        {
            "q": "Which approach would work best for generating innovative ideas?",
            "options": ["Strict constraints with low temperature", "Role prompting as an innovator with high temperature", "Zero-shot prompting without context", "Using only factual questions"],
            "answer": "Role prompting as an innovator with high temperature"
        }
    ],
    "Pydantic & Data Validation": [
        {
            "q": "What is the primary purpose of Pydantic?",
            "options": ["Web development", "Data validation and settings management", "Machine learning model training", "Database management"],
            "answer": "Data validation and settings management"
        },
        {
            "q": "Which Python feature does Pydantic heavily rely on?",
            "options": ["Type hints", "Decorators", "Metaclasses", "Generators"],
            "answer": "Type hints"
        },
        {
            "q": "How does Pydantic handle type coercion?",
            "options": ["It automatically converts types when possible", "It always raises an error for type mismatches", "It ignores type mismatches", "It requires explicit conversion functions"],
            "answer": "It automatically converts types when possible"
        },
        {
            "q": "What is a validator in Pydantic?",
            "options": ["A function that checks API keys", "A method for custom validation logic", "A type of database connection", "A way to speed up model processing"],
            "answer": "A method for custom validation logic"
        },
        {
            "q": "Which method is used to convert a Pydantic model to a dictionary?",
            "options": [".dict()", ".json()", ".export()", ".convert()"],
            "answer": ".dict()"
        },
        {
            "q": "How does Pydantic handle optional fields?",
            "options": ["Using the Optional type or Union[Type, None]", "With the Required class", "Using the Maybe type", "With special optional decorators"],
            "answer": "Using the Optional type or Union[Type, None]"
        },
        {
            "q": "What is the purpose of Field function in Pydantic?",
            "options": ["To create database fields", "To provide additional validation and metadata for model fields", "To define class methods", "To connect to external APIs"],
            "answer": "To provide additional validation and metadata for model fields"
        },
        {
            "q": "Which exception does Pydantic raise when validation fails?",
            "options": ["ValidationError", "ValueError", "TypeError", "PydanticError"],
            "answer": "ValidationError"
        },
        {
            "q": "What is the main advantage of using Pydantic BaseModel?",
            "options": ["Automatic data validation through type annotations", "Faster execution speed", "Smaller memory footprint", "Built-in database ORM"],
            "answer": "Automatic data validation through type annotations"
        },
        {
            "q": "How can you create a recursive model in Pydantic?",
            "options": ["By using forward references", "It's not possible in Pydantic", "By using special recursive types", "By importing recursive modules"],
            "answer": "By using forward references"
        },
        {
            "q": "What does the @validator decorator do in Pydantic?",
            "options": ["Validates user authentication", "Marks a method as a custom validator for specific fields", "Checks database connections", "Validates API responses"],
            "answer": "Marks a method as a custom validator for specific fields"
        },
        {
            "q": "Which method is used to serialize a Pydantic model to JSON?",
            "options": [".json()", ".serialize()", ".to_json()", ".export()"],
            "answer": ".json()"
        },
        {
            "q": "How does Pydantic handle default values?",
            "options": ["By assigning them directly in field definition", "Through a separate defaults module", "Using special default decorators", "By requiring explicit value setting"],
            "answer": "By assigning them directly in field definition"
        },
        {
            "q": "What is the purpose of Config class in a Pydantic model?",
            "options": ["To configure model behavior and settings", "To establish database connections", "To set up API endpoints", "To define UI components"],
            "answer": "To configure model behavior and settings"
        },
        {
            "q": "How can you make a field immutable in Pydantic?",
            "options": ["By setting allow_mutation to False in Field", "Using the @immutable decorator", "By making the field private", "It's not possible in Pydantic"],
            "answer": "By setting allow_mutation to False in Field"
        },
        {
            "q": "What is the difference between @validator and @root_validator?",
            "options": ["@validator validates individual fields, @root_validator validates the entire model", "@validator is for class methods, @root_validator for instance methods", "@validator is faster than @root_validator", "There is no difference"],
            "answer": "@validator validates individual fields, @root_validator validates the entire model"
        },
        {
            "q": "How does Pydantic handle Union types?",
            "options": ["It tries each type in order until one matches", "It always uses the first type", "It requires explicit type specification", "It doesn't support Union types"],
            "answer": "It tries each type in order until one matches"
        },
        {
            "q": "What is the purpose of the const parameter in Field?",
            "options": ["To define constant values that must be matched exactly", "To establish database connections", "To set up constant variables", "To make fields immutable"],
            "answer": "To define constant values that must be matched exactly"
        },
        {
            "q": "How can you create a Pydantic model from a JSON string?",
            "options": ["Using the parse_raw method", "By directly passing JSON to the constructor", "Using the from_json method", "With the load_json function"],
            "answer": "Using the parse_raw method"
        },
        {
            "q": "What is the benefit of using Pydantic with FastAPI?",
            "options": ["Automatic request validation and API documentation", "Faster response times", "Smaller memory usage", "Built-in authentication"],
            "answer": "Automatic request validation and API documentation"
        }
    ],
    "Agentic AI & LangChain": [
        {
            "q": "What is the primary purpose of an AI agent?",
            "options": ["To execute a sequence of actions autonomously", "To serve web pages", "To manage databases", "To train machine learning models"],
            "answer": "To execute a sequence of actions autonomously"
        },
        {
            "q": "Which component is essential for a Level-1 agent?",
            "options": ["Tools", "Memory", "Handoff capability", "Multiple specialized models"],
            "answer": "Tools"
        },
        {
            "q": "What does the ZERO_SHOT_REACT_DESCRIPTION agent type do?",
            "options": ["Uses reasoning and tools without prior examples", "Requires multiple examples to work", "Doesn't use any tools", "Only works with text responses"],
            "answer": "Uses reasoning and tools without prior examples"
        },
        {
            "q": "What is the main purpose of ConversationBufferMemory?",
            "options": ["To store and recall conversation history", "To increase processing speed", "To connect to databases", "To manage API keys"],
            "answer": "To store and recall conversation history"
        },
        {
            "q": "Which capability defines a Level-3 agent?",
            "options": ["Tools + Memory + Handoff", "Only basic tool usage", "Just memory without tools", "Only handoff capability"],
            "answer": "Tools + Memory + Handoff"
        },
        {
            "q": "What is 'handoff' in agentic AI?",
            "options": ["Transferring control between specialized agents", "Handling offline operations", "Managing hardware resources", "Updating agent software"],
            "answer": "Transferring control between specialized agents"
        },
        {
            "q": "How does ConversationEntityMemory differ from ConversationBufferMemory?",
            "options": ["It focuses on tracking entities rather than full conversation", "It is faster but less accurate", "It uses less memory", "It doesn't store any history"],
            "answer": "It focuses on tracking entities rather than full conversation"
        },
        {
            "q": "What is the primary advantage of using tools with agents?",
            "options": ["Access to external capabilities and information", "Faster response times", "Smaller model size", "Reduced API costs"],
            "answer": "Access to external capabilities and information"
        },
        {
            "q": "Which LangChain component is used to create custom tools?",
            "options": ["Python functions with @tool decorator", "Special tool classes", "Tool configuration files", "External tool APIs"],
            "answer": "Python functions with @tool decorator"
        },
        {
            "q": "What is the purpose of an agent executor?",
            "options": ["To run the agent's decision loop", "To manage memory allocation", "To handle API authentication", "To train the agent model"],
            "answer": "To run the agent's decision loop"
        },
        {
            "q": "How does a router agent work?",
            "options": ["It directs queries to specialized agents", "It manages network connections", "It encrypts communications", "It compresses data"],
            "answer": "It directs queries to specialized agents"
        },
        {
            "q": "What is the benefit of multi-agent systems?",
            "options": ["Specialization and parallel problem solving", "Simpler code structure", "Faster individual agents", "Smaller memory footprint"],
            "answer": "Specialization and parallel problem solving"
        },
        {
            "q": "Which memory type would be best for maintaining long-term context?",
            "options": ["ConversationSummaryMemory", "ConversationBufferMemory", "EntityMemory", "No memory"],
            "answer": "ConversationSummaryMemory"
        },
        {
            "q": "What is the ReAct framework in agent design?",
            "options": ["Reasoning + Acting", "Real-time Action", "Response Activation", "Reactive Acting"],
            "answer": "Reasoning + Acting"
        },
        {
            "q": "How can agents handle tool execution errors?",
            "options": ["Through error handling and retry mechanisms", "By ignoring the errors", "By restarting the agent", "By switching to a different model"],
            "answer": "Through error handling and retry mechanisms"
        },
        {
            "q": "What is the purpose of the initialize_agent function?",
            "options": ["To create an agent with specified tools and LLM", "To start a new memory buffer", "To connect to external APIs", "To train the agent model"],
            "answer": "To create an agent with specified tools and LLM"
        },
        {
            "q": "Which component allows agents to access real-time information?",
            "options": ["Search tools", "Memory buffers", "Other agents", "Larger models"],
            "answer": "Search tools"
        },
        {
            "q": "What is the advantage of using vector stores with agents?",
            "options": ["Efficient semantic search and retrieval", "Faster tool execution", "Smaller memory usage", "Simpler code structure"],
            "answer": "Efficient semantic search and retrieval"
        },
        {
            "q": "How can agents maintain consistency across long conversations?",
            "options": ["Through appropriate memory management", "By using larger models", "By restarting frequently", "By asking users to repeat information"],
            "answer": "Through appropriate memory management"
        },
        {
            "q": "What distinguishes a Level-2 agent from a Level-1 agent?",
            "options": ["Use of multiple tools", "Faster response time", "Smaller size", "Better accuracy"],
            "answer": "Use of multiple tools"
        }
    ],
    "LLM Fundamentals": [
        {
            "q": "What does LLM stand for in AI?",
            "options": ["Large Language Model", "Long Learning Memory", "Linguistic Logic Module", "Linear Language Matrix"],
            "answer": "Large Language Model"
        },
        {
            "q": "Which architecture do most modern LLMs use?",
            "options": ["Transformer", "CNN", "RNN", "LSTM"],
            "answer": "Transformer"
        },
        {
            "q": "What is the purpose of attention mechanism in transformers?",
            "options": ["To weigh the importance of different words", "To increase processing speed", "To reduce memory usage", "To handle multiple languages"],
            "answer": "To weigh the importance of different words"
        },
        {
            "q": "What does 'tokenization' mean in LLMs?",
            "options": ["Splitting text into smaller units for processing", "Creating security tokens", "Generating unique identifiers", "Authenticating users"],
            "answer": "Splitting text into smaller units for processing"
        },
        {
            "q": "Which training approach is used for foundation models?",
            "options": ["Self-supervised learning on large text corpora", "Supervised learning with labeled data", "Reinforcement learning with human feedback", "Unsupervised clustering"],
            "answer": "Self-supervised learning on large text corpora"
        },
        {
            "q": "What is 'fine-tuning' in the context of LLMs?",
            "options": ["Adapting a pre-trained model to specific tasks", "Making the model smaller", "Improving processing speed", "Adding new languages"],
            "answer": "Adapting a pre-trained model to specific tasks"
        },
        {
            "q": "What does RLHF stand for?",
            "options": ["Reinforcement Learning from Human Feedback", "Randomized Learning from Human Features", "Recursive Logic for Human Feedback", "Reinforced Language Human Framework"],
            "answer": "Reinforcement Learning from Human Feedback"
        },
        {
            "q": "What is the primary limitation of LLMs?",
            "options": ["Lack of true understanding and reasoning", "Slow processing speed", "High memory requirements", "Difficulty with grammar"],
            "answer": "Lack of true understanding and reasoning"
        },
        {
            "q": "What is 'hallucination' in LLMs?",
            "options": ["Generating plausible but incorrect information", "Processing visual images", "Creating dream-like narratives", "Forgetting previous context"],
            "answer": "Generating plausible but incorrect information"
        },
        {
            "q": "Which technique helps reduce hallucination?",
            "options": ["Retrieval-Augmented Generation (RAG)", "Increasing model size", "Using higher temperature", "Adding more parameters"],
            "answer": "Retrieval-Augmented Generation (RAG)"
        },
        {
            "q": "What is the purpose of temperature parameter in LLMs?",
            "options": ["To control randomness of outputs", "To regulate processing speed", "To manage memory usage", "To adjust model size"],
            "answer": "To control randomness of outputs"
        },
        {
            "q": "What does 'context window' refer to?",
            "options": ["The amount of text a model can process at once", "The user interface for the model", "The training data size", "The model's application area"],
            "answer": "The amount of text a model can process at once"
        },
        {
            "q": "Which approach helps with tasks beyond the context window?",
            "options": ["Summarization and memory management", "Using a larger model", "Increasing temperature", "Adding more training data"],
            "answer": "Summarization and memory management"
        },
        {
            "q": "What is transfer learning in the context of LLMs?",
            "options": ["Applying knowledge from one task to another", "Moving models between servers", "Changing model architectures", "Transferring data between formats"],
            "answer": "Applying knowledge from one task to another"
        },
        {
            "q": "What distinguishes a foundation model?",
            "options": ["Trained on broad data and adaptable to various tasks", "Designed for a specific application", "Smaller and faster than other models", "Doesn't require fine-tuning"],
            "answer": "Trained on broad data and adaptable to various tasks"
        },
        {
            "q": "What is the purpose of top-k sampling?",
            "options": ["To limit vocabulary choices to k most likely tokens", "To select the top k models", "To use k times more data", "To run k parallel processes"],
            "answer": "To limit vocabulary choices to k most likely tokens"
        },
        {
            "q": "Which metric is commonly used to evaluate LLMs?",
            "options": ["Perplexity", "Accuracy", "Precision", "Recall"],
            "answer": "Perplexity"
        },
        {
            "q": "What is few-shot learning?",
            "options": ["Learning from a few examples provided in the prompt", "Learning with limited computational resources", "Training on a small dataset", "Learning only a few concepts"],
            "answer": "Learning from a few examples provided in the prompt"
        },
        {
            "q": "What is the primary advantage of encoder-decoder architectures?",
            "options": ["Effective for sequence-to-sequence tasks", "Faster training time", "Smaller model size", "Better for classification tasks"],
            "answer": "Effective for sequence-to-sequence tasks"
        },
        {
            "q": "What does 'emergent ability' mean in LLMs?",
            "options": ["Capabilities that appear in larger models but not smaller ones", "Skills learned from emergency situations", "Abilities to handle emergencies", "Features that emerge during training"],
            "answer": "Capabilities that appear in larger models but not smaller ones"
        }
    ],
    "AI Ethics & Safety": [
        {
            "q": "What is the primary goal of AI alignment?",
            "options": ["Ensuring AI systems act in accordance with human values", "Making AI models faster", "Reducing computational costs", "Improving accuracy on benchmarks"],
            "answer": "Ensuring AI systems act in accordance with human values"
        },
        {
            "q": "Which technique helps reduce bias in AI systems?",
            "options": ["Diverse training data and bias mitigation techniques", "Using larger models", "Increasing training time", "Adding more parameters"],
            "answer": "Diverse training data and bias mitigation techniques"
        },
        {
            "q": "What is 'fairness' in AI context?",
            "options": ["Just treatment without bias or discrimination", "Equal processing speed for all users", "Consistent output length", "Uniform model size"],
            "answer": "Just treatment without bias or discrimination"
        },
        {
            "q": "Why is transparency important in AI systems?",
            "options": ["To understand how decisions are made", "To make models faster", "To reduce memory usage", "To improve accuracy"],
            "answer": "To understand how decisions are made"
        },
        {
            "q": "What does 'interpretability' refer to in AI?",
            "options": ["Understanding how a model arrives at its outputs", "Translating between languages", "Explaining AI to non-experts", "Converting model formats"],
            "answer": "Understanding how a model arrives at its outputs"
        },
        {
            "q": "Which approach helps with AI safety?",
            "options": ["Red teaming and adversarial testing", "Using smaller models", "Limiting training data", "Reducing model parameters"],
            "answer": "Red teaming and adversarial testing"
        },
        {
            "q": "What is the 'alignment problem' in AI?",
            "options": ["The challenge of aligning AI goals with human values", "Matching training and test distributions", "Aligning model parameters", "Synchronizing multiple models"],
            "answer": "The challenge of aligning AI goals with human values"
        },
        {
            "q": "Why is consent important in AI data collection?",
            "options": ["To respect privacy and autonomy", "To improve model performance", "To reduce storage costs", "To simplify data processing"],
            "answer": "To respect privacy and autonomy"
        },
        {
            "q": "What is 'model cards'?",
            "options": ["Documentation of model capabilities and limitations", "Hardware components for AI", "Training data certificates", "API access cards"],
            "answer": "Documentation of model capabilities and limitations"
        },
        {
            "q": "Which principle emphasizes minimizing potential harm?",
            "options": ["Non-maleficence", "Beneficence", "Autonomy", "Justice"],
            "answer": "Non-maleficence"
        },
        {
            "q": "What does 'value loading' refer to in AI safety?",
            "options": ["Instilling ethical principles in AI systems", "Loading model parameters", "Importing training data", "Initializing weights"],
            "answer": "Instilling ethical principles in AI systems"
        },
        {
            "q": "Why is reproducibility important in AI research?",
            "options": ["To verify results and build on previous work", "To make models faster", "To reduce costs", "To simplify implementations"],
            "answer": "To verify results and build on previous work"
        },
        {
            "q": "What is the precautionary principle in AI ethics?",
            "options": ["Taking caution in the face of potential risks", "Preparing for emergencies", "Preventing all possible errors", "Avoiding innovation"],
            "answer": "Taking caution in the face of potential risks"
        },
        {
            "q": "Which approach helps address privacy concerns in AI?",
            "options": ["Differential privacy and federated learning", "Using larger models", "Increasing training data", "Adding more parameters"],
            "answer": "Differential privacy and federated learning"
        },
        {
            "q": "What is 'algorithmic accountability'?",
            "options": ["Taking responsibility for AI system outcomes", "Counting algorithm steps", "Measuring model performance", "Tracking training time"],
            "answer": "Taking responsibility for AI system outcomes"
        },
        {
            "q": "Why is diversity important in AI development teams?",
            "options": ["To reduce bias and consider multiple perspectives", "To increase workforce size", "To reduce costs", "To speed up development"],
            "answer": "To reduce bias and consider multiple perspectives"
        },
        {
            "q": "What is 'model stealing'?",
            "options": ["Unauthorized extraction of model parameters", "Taking physical hardware", "Copying training data", "Duplicating API keys"],
            "answer": "Unauthorized extraction of model parameters"
        },
        {
            "q": "Which technique helps prevent unauthorized model access?",
            "options": ["API rate limiting and authentication", "Using smaller models", "Reducing model accuracy", "Limiting training data"],
            "answer": "API rate limiting and authentication"
        },
        {
            "q": "What is the goal of 'value alignment'?",
            "options": ["Ensuring AI systems reflect human ethical values", "Matching model parameters", "Aligning training objectives", "Synchronizing multiple models"],
            "answer": "Ensuring AI systems reflect human ethical values"
        },
        {
            "q": "Why is ongoing monitoring important for deployed AI systems?",
            "options": ["To detect and address issues as they arise", "To increase speed", "To reduce costs", "To simplify maintenance"],
            "answer": "To detect and address issues as they arise"
        }
    ]
}

# Flatten questions into a single list with theme information
questions_list = []
for theme, theme_questions in themes.items():
    for q in theme_questions:
        q["theme"] = theme
        questions_list.append(q)

# Shuffle questions for variety
random.shuffle(questions_list)

# ------------------------------
# Streamlit UI
# ------------------------------
st.markdown('<h1 class="main-header">🧠 AI Mastery Quiz</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Test your knowledge across 5 key AI domains with 100 MCQs</p>', unsafe_allow_html=True)

# Initialize session state
if "score" not in st.session_state:
    st.session_state.score = 0
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "answered" not in st.session_state:
    st.session_state.answered = False
if "selected_option" not in st.session_state:
    st.session_state.selected_option = None
if "show_results" not in st.session_state:
    st.session_state.show_results = False

# Sidebar for progress and theme distribution
with st.sidebar:
    st.header("Quiz Progress")
    progress = st.session_state.q_index / len(questions_list)
    st.progress(progress)
    st.write(f"Question {st.session_state.q_index + 1} of {len(questions_list)}")
    st.write(f"Score: {st.session_state.score}")
    
    st.header("Themes Distribution")
    theme_counts = {theme: 0 for theme in themes.keys()}
    for i in range(st.session_state.q_index):
        theme_counts[questions_list[i]["theme"]] += 1
    
    for theme, count in theme_counts.items():
        st.write(f"{theme}: {count}")

# Show current question or results
if not st.session_state.show_results:
    q = questions_list[st.session_state.q_index]
    
    st.markdown(f'<div class="category-tag">{q["theme"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="question-container"><h3>{q["q"]}</h3></div>', unsafe_allow_html=True)
    
    # Display options
    option = st.radio("Select your answer:", q["options"], key=st.session_state.q_index)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Submit Answer") and not st.session_state.answered:
            st.session_state.answered = True
            st.session_state.selected_option = option
            
            if option == q["answer"]:
                st.session_state.score += 1
                st.success("✅ Correct!")
            else:
                st.error(f"❌ Incorrect! The correct answer is: {q['answer']}")
    
    with col2:
        if st.session_state.answered:
            if st.button("Next Question"):
                st.session_state.q_index += 1
                st.session_state.answered = False
                st.session_state.selected_option = None
                
                if st.session_state.q_index >= len(questions_list):
                    st.session_state.show_results = True
                st.rerun()

else:
    # Show final results
    st.balloons()
    st.markdown(f'<h2 class="main-header">🎉 Quiz Completed!</h2>', unsafe_allow_html=True)
    st.markdown(f'<h3 class="score-display">Your Score: {st.session_state.score}/{len(questions_list)}</h3>', unsafe_allow_html=True)
    
    # Calculate percentage
    percentage = (st.session_state.score / len(questions_list)) * 100
    
    # Performance assessment
    if percentage >= 90:
        st.success("🏆 Outstanding! You have exceptional AI knowledge!")
    elif percentage >= 75:
        st.success("👍 Excellent! You have strong AI understanding!")
    elif percentage >= 60:
        st.info("💡 Good job! You have a solid foundation in AI concepts!")
    else:
        st.warning("📚 Keep learning! Review the concepts and try again!")
    
    # Theme-wise performance
    st.subheader("Theme-wise Performance")
    theme_scores = {theme: {"correct": 0, "total": 0} for theme in themes.keys()}
    
    for i, q in enumerate(questions_list):
        theme = q["theme"]
        theme_scores[theme]["total"] += 1
        if i < st.session_state.q_index:
            # For answered questions, check if correct
            if st.session_state.selected_option == q["answer"]:
                theme_scores[theme]["correct"] += 1
    
    for theme, scores in theme_scores.items():
        if scores["total"] > 0:
            theme_percentage = (scores["correct"] / scores["total"]) * 100
            st.write(f"{theme}: {scores['correct']}/{scores['total']} ({theme_percentage:.1f}%)")
            st.progress(theme_percentage / 100)
    
    if st.button("Restart Quiz"):
        st.session_state.score = 0
        st.session_state.q_index = 0
        st.session_state.answered = False
        st.session_state.selected_option = None
        st.session_state.show_results = False
        random.shuffle(questions_list)
        st.rerun()