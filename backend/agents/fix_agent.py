import os
from typing import List, Dict, Any
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

class FixAgent:
    def __init__(self, model_name: str = "gpt-4-turbo-preview"):
        self.llm = ChatOpenAI(model=model_name, temperature=0)

    def generate_fix(self, repo_path: str, error: Dict[str, Any]) -> str:
        """Generates a fix for a specific error."""
        file_path = os.path.join(repo_path, error['file'])
        
        # Read the FULL file content
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            return f"Error: File {error['file']} not found."

        # Construct specific prompt based on bug type
        system_prompt = "You are an expert Autonomous DevOps Agent. Your goal is to fix the code to pass CI/CD checks."
        
        user_prompt = f"""
        I have a {error['type']} error in `{error['file']}` at line {error['line']}.
        Error Message: {error['message']}

        Below is the content of the file:
        
        ```python
        {content}
        ```

        Task:
        1. Analyze the error and the file content.
        2. Fix the error. Ensure you handle imports if missing.
        3. Maintain the existing style and logic as much as possible.
        4. Return the **ENTIRE** corrected file content. Do not return partial snippets or diffs. 
        5. Output ONLY the code, inside a python code block.
        """

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", user_prompt)
        ])

        chain = prompt | self.llm
        
        response = chain.invoke({})
        
        # Extract code from markdown block if present
        fixed_code = response.content
        if "```python" in fixed_code:
            fixed_code = fixed_code.split("```python")[1].split("```")[0].strip()
        elif "```" in fixed_code:
            fixed_code = fixed_code.split("```")[1].split("```")[0].strip()

        return fixed_code

    def apply_fix(self, repo_path: str, error: Dict, fixed_code: str):
        """Applies the fix to the file."""
        # Now we just overwrite the file because we requested the full file
        # Validation: check if fixed_code is not empty and roughly similar size (safety check?)
        # For hackathon, just write it.
        pass
