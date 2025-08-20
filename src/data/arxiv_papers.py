import requests
import re
import xml.etree.ElementTree as ET
import time
from datetime import datetime
from langchain_community.document_loaders import PyMuPDFLoader
from typing import List, Dict, Optional



class ArxivPapers:
    """Simple class to fetch papers from Hugging Face and search arXiv"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }
        self.keywords = ['LLM', 'RAG', 'computer vision', 'NLP', 'large language model', 
                        'retrieval augmented generation', 'transformer', 'diffusion']
    
    def get_todays_papers(self, date_str: Optional[str] = None, limit: int = 1) -> List[Dict]:
        """Get papers from HF and arXiv keyword search"""
        if not date_str:
            date_str = datetime.now().strftime('%Y-%m-%d')
        
        papers = []
        
        # 1. Get HF papers
        hf_papers = self._fetch_hf_papers(date_str, limit)
        papers.extend(hf_papers)
        print(f"Found {len(hf_papers)} papers from Hugging Face")
        
        if len(papers) < limit:
            # 2. Search arXiv by keywords
            keyword_papers = self._search_arxiv_keywords(limit)
            papers.extend(keyword_papers)
            print(f"Found {len(keyword_papers)} papers from arXiv keyword search")
        
        papers = self._remove_duplicates(papers)
        
        for paper in papers:
            loader = PyMuPDFLoader(paper['pdf_url'])
            data = loader.load()
            paper['content'] = data
            
        return papers
    
    def _fetch_hf_papers(self, date_str: str, limit: int = 1) -> List[Dict]:
        """Extract papers from Hugging Face daily page"""
        url = f"https://huggingface.co/papers/date/{date_str}"
        print(f"Fetching HF papers for {date_str}")
        try:
            response = requests.get(url, headers=self.headers, timeout=15)
            if response.status_code != 200:
                return []
            
            # Extract arXiv IDs from HTML
            arxiv_ids = set(re.findall(r'(\d{4}\.\d{4,5}(?:v\d+)?)', response.text))
            
            papers = []
            for arxiv_id in list(arxiv_ids)[:limit]:
                paper = self._fetch_arxiv_paper(arxiv_id)
                if paper:
                    paper['source'] = 'huggingface'
                    papers.append(paper)
                time.sleep(0.1)  # Rate limit
            
            return papers
            
        except Exception as e:
            print(f"Error fetching HF papers: {e}")
            return []
    
    def _search_arxiv_keywords(self, limit: int = 1) -> List[Dict]:
        """Search arXiv using keywords"""
        papers = []
        
        for keyword in self.keywords[:5]:  # Limit keywords
            try:
                query = f'abs:"{keyword}"'
                url = f"http://export.arxiv.org/api/query?search_query={requests.utils.quote(query)}&max_results=5&sortBy=submittedDate&sortOrder=descending"
                
                response = requests.get(url, timeout=10)
                if response.status_code == 200:
                    root = ET.fromstring(response.content)
                    entries = root.findall('{http://www.w3.org/2005/Atom}entry')
                    
                    for entry in entries:
                        published = entry.find('{http://www.w3.org/2005/Atom}published')
                        if published is not None and self._is_recent(published.text):
                            paper = self._parse_arxiv_entry(entry)
                            if paper and len(papers) < limit:
                                paper['source'] = f'arxiv-{keyword}'
                                papers.append(paper)
                
                time.sleep(0.1)  # Rate limit
                
            except Exception as e:
                print(f"Error searching keyword '{keyword}': {e}")
                continue
        
        return papers
    
    def _fetch_arxiv_paper(self, arxiv_id: str) -> Optional[Dict]:
        """Fetch single paper from arXiv by ID"""
        try:
            url = f"http://export.arxiv.org/api/query?id_list={arxiv_id}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                root = ET.fromstring(response.content)
                entry = root.find('{http://www.w3.org/2005/Atom}entry')
                return self._parse_arxiv_entry(entry) if entry is not None else None
                
        except Exception as e:
            print(f"Error fetching {arxiv_id}: {e}")
            return None
    
    def _parse_arxiv_entry(self, entry) -> Dict:
        """Parse arXiv XML entry into paper dict"""
        title = entry.find('{http://www.w3.org/2005/Atom}title')
        summary = entry.find('{http://www.w3.org/2005/Atom}summary')
        published = entry.find('{http://www.w3.org/2005/Atom}published')
        paper_id = entry.find('{http://www.w3.org/2005/Atom}id')
        
        # Extract authors
        authors = []
        for author in entry.findall('{http://www.w3.org/2005/Atom}author'):
            name = author.find('{http://www.w3.org/2005/Atom}name')
            if name is not None:
                authors.append(name.text)
        
        # Extract arXiv ID
        arxiv_id = paper_id.text.split('/')[-1] if paper_id is not None else None
        
        return {
            'title': title.text.strip() if title is not None else '',
            'summary': summary.text.strip() if summary is not None else '',
            'authors': authors,
            'published': published.text if published is not None else '',
            'arxiv_id': arxiv_id,
            'arxiv_link': paper_id.text if paper_id is not None else '',
            'pdf_url': f"https://arxiv.org/pdf/{arxiv_id}.pdf" if arxiv_id else ''
        }
    
    def _is_recent(self, date_str: str) -> bool:
        """Check if paper is from last 7 days"""
        try:
            paper_date = datetime.strptime(date_str[:10], '%Y-%m-%d')
            return (datetime.now() - paper_date).days <= 7
        except Exception:
            return True  # Include if can't parse date
    
    def _remove_duplicates(self, papers: List[Dict]) -> List[Dict]:
        """Remove duplicate papers by arXiv ID"""
        seen = set()
        unique = []
        
        for paper in papers:
            arxiv_id = paper.get('arxiv_id')
            if arxiv_id and arxiv_id not in seen:
                seen.add(arxiv_id)
                unique.append(paper)
        
        return unique


# Usage example
if __name__ == "__main__":
    fetcher = ArxivPapers()
    papers = fetcher.get_todays_papers()
    
    print(f"\nFound {len(papers)} unique papers")
    for i, paper in enumerate(papers[:5]):
        print(f"\n{i+1}. {paper['title']}")
        print(f"   Authors: {', '.join(paper['authors'][:2])}...")
        print(f"   Source: {paper['source']}")
        print(f"   PDF: {paper['pdf_url']}")
        print(f"   Content: {paper['content'][0].page_content[:200]}")