# fastapi app to serve the API

from fastapi import FastAPI, HTTPException
from src.data.arxiv_papers import ArxivPapers
from src.agents.take_away_writer import TakeAwayWriterAgent
import uvicorn
from dotenv import load_dotenv


load_dotenv()

app = FastAPI(title="Scientific News Agent", description="API for fetching papers and generating friendly takeaways")

# Initialize the takeaway agent
takeaway_agent = TakeAwayWriterAgent()

@app.get("/api/papers")
async def get_papers(date: str = None, limit: int = 1):
    """Get papers from arXiv and Hugging Face for a given date."""
    papers = ArxivPapers().get_todays_papers(date, limit)
    return papers

@app.post("/api/papers/{arxiv_id}/takeaway")
async def generate_takeaway_for_paper(arxiv_id: str):
    """Generate a friendly takeaway for a specific paper by its arXiv ID."""
    try:
        # Get the specific paper
        papers = ArxivPapers().get_todays_papers()
        paper = next((p for p in papers if p.get('arxiv_id') == arxiv_id), None)
        
        if not paper:
            raise HTTPException(status_code=404, detail=f"Paper with arXiv ID {arxiv_id} not found")
        
        # Generate takeaway
        result = takeaway_agent.generate_takeaway_from_paper_dict(paper)
        
        if not result["success"]:
            raise HTTPException(status_code=500, detail=f"Failed to generate takeaway: {result['error']}")
        
        return {
            "arxiv_id": arxiv_id,
            "title": paper.get("title", ""),
            "takeaway": result["takeaway"],
            "generated_at": paper.get("published", "")
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/papers/takeaways")
async def get_papers_with_takeaways(date: str = None, limit: int = 1):
    """Get papers with auto-generated takeaways for a given date."""
    try:
        # Get papers
        papers = ArxivPapers().get_todays_papers(date)
        
        # Limit the number of papers to process (for performance)
        papers_to_process = papers[:limit]
        
        results = []
        for paper in papers_to_process:
            try:
                # Generate takeaway for each paper
                takeaway_result = takeaway_agent.generate_takeaway_from_paper_dict(paper)
                
                paper_with_takeaway = {
                    "arxiv_id": paper.get("arxiv_id", ""),
                    "title": paper.get("title", ""),
                    "authors": paper.get("authors", []),
                    "summary": paper.get("summary", ""),
                    "published": paper.get("published", ""),
                    "pdf_url": paper.get("pdf_url", ""),
                    "source": paper.get("source", ""),
                    "takeaway": takeaway_result["takeaway"] if takeaway_result["success"] else "Could not generate takeaway",
                    "takeaway_success": takeaway_result["success"]
                }
                
                results.append(paper_with_takeaway)
                
            except Exception as e:
                # Continue with other papers if one fails
                paper_with_takeaway = {
                    "arxiv_id": paper.get("arxiv_id", ""),
                    "title": paper.get("title", ""),
                    "authors": paper.get("authors", []),
                    "summary": paper.get("summary", ""),
                    "published": paper.get("published", ""),
                    "pdf_url": paper.get("pdf_url", ""),
                    "source": paper.get("source", ""),
                    "takeaway": f"Error generating takeaway: {str(e)}",
                    "takeaway_success": False
                }
                results.append(paper_with_takeaway)
        
        return {
            "papers": results,
            "total_processed": len(results),
            "date": date
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process papers: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)