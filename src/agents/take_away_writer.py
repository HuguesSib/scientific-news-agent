"""
LangGraph agent for generating friendly takeaways from scientific papers.
"""

from typing import Dict, TypedDict
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langgraph.graph import StateGraph, END


class TakeAwayState(TypedDict):
    """State for the takeaway generation workflow."""
    paper_content: str
    paper_title: str
    paper_summary: str
    paper_url: str
    arxiv_id: str
    takeaway: str
    error: str


class TakeAwayWriterAgent:
    """LangGraph agent that generates friendly takeaways from scientific papers."""
    
    def __init__(self, model_name: str = "gpt-4.1"):
        """Initialize the agent with an LLM model."""
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.7,
            max_tokens=800
        )
        self.workflow = self._build_workflow()
    
    def _build_workflow(self) -> StateGraph:
        """Build the LangGraph workflow for takeaway generation (simplified to one step)."""
        workflow = StateGraph(TakeAwayState)
        
        # Add single node for generating takeaway
        workflow.add_node("generate_takeaway", self._generate_takeaway)
        
        # Add edges
        workflow.set_entry_point("generate_takeaway")
        workflow.add_edge("generate_takeaway", END)
        
        return workflow.compile()
    
    def _generate_takeaway(self, state: TakeAwayState) -> Dict:
        """Generate a friendly takeaway for juniors in the field in one LLM call."""
        try:
            # Truncate content if too long (for token limits)
            content = state["paper_content"][:6000] if len(state["paper_content"]) > 6000 else state["paper_content"]
            
            system_prompt = """You are a senior researcher who mentors junior researchers. You excel at breaking down 
            complex research into comprehensive, engaging takeaways for people who have some background in the field 
            but aren't experts yet.
            
            Your goal is to create takeaways that are:
            - Comprehensive yet accessible for junior researchers
            - Well-structured in markdown format
            - Light and engaging in tone with strategic emoji use 🎯
            - Start with a catchy, memorable title
            - Include the paper URL for easy reference
            - Focus on practical implications and actionable insights
            
            Format your response in markdown as follows:
            
            # 🔥 [Catchy Title That Captures the Main Innovation/Impact]
            
            **Paper:** [Paper Title]  
            **Link:** [Paper URL]
            
            ## 🎯 What's This About?
            • [Main problem/challenge addressed]
            • [Core innovation or approach]
            
            ## 🔧 Key Technical Insights
            • [Main technical contribution]
            • [Novel method or architecture details]
            • [Important results or performance gains]
            
            ## 💡 Why This Matters for You
            • [Practical applications in your research]
            • [How this could impact your current work]
            • [Future research directions this opens up]
            
            ## 🚀 Bottom Line
            [2-3 sentences summarizing the key takeaway and why junior researchers should care]
            
            Keep it conversational, informative, and actionable. Use emojis strategically but don't overdo it."""
            
            title = state.get("paper_title", "Unknown")
            summary = state.get("paper_summary", "Not provided")
            paper_url = state.get("paper_url", "")
            arxiv_id = state.get("arxiv_id", "")
            
            # Construct the paper URL if not provided
            if not paper_url and arxiv_id:
                paper_url = f"https://arxiv.org/abs/{arxiv_id}"
            elif not paper_url:
                paper_url = "URL not available"
            
            human_prompt = f"""
            Paper Title: "{title}"
            Paper URL: {paper_url}
            Abstract: {summary}
            Full Content: {content}
            
            Create a comprehensive, well-structured markdown takeaway for junior researchers in the field. 
            Follow the exact format specified in the system prompt, including the catchy title, paper URL, 
            and all the required sections. Focus on what they need to know and why it matters for their work.
            """
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=human_prompt)
            ]
            
            response = self.llm.invoke(messages)
            
            # Basic cleanup
            takeaway = response.content.strip()
            
            print(takeaway)
            return {
                **state,
                "takeaway": takeaway
            }
            
        except Exception as e:
            return {
                **state,
                "error": f"Error generating takeaway: {str(e)}"
            }
    
    def generate_takeaway(self, paper_content: str, paper_title: str = "", paper_summary: str = "", paper_url: str = "", arxiv_id: str = "") -> Dict:
        """
        Generate a friendly takeaway from paper content.
        
        Args:
            paper_content: The full text content of the paper
            paper_title: The title of the paper
            paper_summary: The abstract/summary of the paper
            paper_url: The URL/link to the paper
            arxiv_id: The arXiv ID if available
            
        Returns:
            Dict with takeaway and metadata
        """
        initial_state = TakeAwayState(
            paper_content=paper_content,
            paper_title=paper_title,
            paper_summary=paper_summary,
            paper_url=paper_url,
            arxiv_id=arxiv_id,
            takeaway="",
            error=""
        )
        
        # Run the workflow
        result = self.workflow.invoke(initial_state)
        
        return {
            "takeaway": result.get("takeaway", ""),
            "error": result.get("error", ""),
            "success": bool(result.get("takeaway")) and not result.get("error")
        }
    
    def generate_takeaway_from_paper_dict(self, paper: Dict) -> Dict:
        """
        Generate takeaway from a paper dictionary (as returned by ArxivPapers).
        
        Args:
            paper: Paper dictionary with title, summary, content, etc.
            
        Returns:
            Dict with takeaway and metadata
        """
        # Extract content from PyMuPDF loader format
        content = ""
        if "content" in paper and paper["content"]:
            # Join all page contents
            content = "\n".join([doc.page_content for doc in paper["content"]])
        
        return self.generate_takeaway(
            paper_content=content,
            paper_title=paper.get("title", ""),
            paper_summary=paper.get("summary", ""),
            paper_url=paper.get("arxiv_link", ""),
            arxiv_id=paper.get("arxiv_id", "")
        )


# Example usage
if __name__ == "__main__":
    # Example with mock paper data
    agent = TakeAwayWriterAgent()
    
    mock_paper = {
        "title": "Attention Is All You Need",
        "summary": "We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.",
        "arxiv_id": "1706.03762",
        "arxiv_link": "https://arxiv.org/abs/1706.03762",
        "content": [type('obj', (object,), {
            'page_content': """
            The dominant sequence transduction models are based on complex recurrent or 
            convolutional neural networks that include an encoder and a decoder. The best 
            performing models also connect the encoder and decoder through an attention 
            mechanism. We propose a new simple network architecture, the Transformer, 
            based solely on attention mechanisms, dispensing with recurrence and convolutions 
            entirely. Experiments on two machine translation tasks show these models to be 
            superior in quality while being more parallelizable and requiring significantly 
            less time to train. The Transformer uses multi-head self-attention to allow 
            the model to jointly attend to information from different representation 
            subspaces at different positions.
            """
        })()]
    }
    
    print("🧪 Testing simplified TakeAwayWriterAgent...")
    result = agent.generate_takeaway_from_paper_dict(mock_paper)
    
    if result["success"]:
        print("✅ Generated takeaway:")
        print(result['takeaway'])
    else:
        print(f"❌ Error: {result['error']}")
