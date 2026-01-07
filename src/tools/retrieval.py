"""
Paper Retrieval Tool - Fetches academic papers from Semantic Scholar

This is a TOOL that agents can use to gather information from the real world.
"""

import requests
from typing import List, Optional
from ..state import Paper


class PaperRetriever:
    """Fetches papers from Semantic Scholar API"""

    def __init__(self):
        self.base_url = "https://api.semanticscholar.org/graph/v1"
        self.headers = {
            "Content-Type": "application/json"
        }

    def search_papers(
        self,
        query: str,
        limit: int = 10,
        fields: Optional[List[str]] = None
    ) -> List[Paper]:
        """
        Search for papers matching a query.

        Args:
            query: Search query (e.g., "transformers in NLP")
            limit: Max number of papers to return
            fields: Which fields to retrieve

        Returns:
            List of Paper objects
        """
        if fields is None:
            fields = [
                "paperId",
                "title",
                "abstract",
                "authors",
                "year",
                "citationCount",
                "url"
            ]

        # Semantic Scholar search endpoint
        url = f"{self.base_url}/paper/search"
        params = {
            "query": query,
            "limit": limit,
            "fields": ",".join(fields)
        }

        try:
            response = requests.get(url, params=params, headers=self.headers)
            response.raise_for_status()
            data = response.json()

            papers = []
            for item in data.get("data", []):
                # Handle missing abstracts
                abstract = item.get("abstract") or "No abstract available"

                # Extract author names
                authors = [
                    author.get("name", "Unknown")
                    for author in item.get("authors", [])
                ]

                paper = Paper(
                    paper_id=item.get("paperId", ""),
                    title=item.get("title", "Untitled"),
                    abstract=abstract,
                    authors=authors,
                    year=item.get("year", 0),
                    url=item.get("url", ""),
                    citation_count=item.get("citationCount", 0),
                    relevance_score=None  # Will be set during filtering
                )
                papers.append(paper)

            return papers

        except requests.RequestException as e:
            print(f"Error fetching papers: {e}")
            return []

    def get_paper_by_id(self, paper_id: str) -> Optional[Paper]:
        """
        Retrieve a specific paper by its ID.

        Args:
            paper_id: Semantic Scholar paper ID

        Returns:
            Paper object or None if not found
        """
        url = f"{self.base_url}/paper/{paper_id}"
        params = {
            "fields": "paperId,title,abstract,authors,year,citationCount,url"
        }

        try:
            response = requests.get(url, params=params, headers=self.headers)
            response.raise_for_status()
            item = response.json()

            abstract = item.get("abstract") or "No abstract available"
            authors = [
                author.get("name", "Unknown")
                for author in item.get("authors", [])
            ]

            return Paper(
                paper_id=item.get("paperId", ""),
                title=item.get("title", "Untitled"),
                abstract=abstract,
                authors=authors,
                year=item.get("year", 0),
                url=item.get("url", ""),
                citation_count=item.get("citationCount", 0),
                relevance_score=None
            )

        except requests.RequestException as e:
            print(f"Error fetching paper {paper_id}: {e}")
            return None

    def search_multiple_queries(
        self,
        queries: List[str],
        papers_per_query: int = 5
    ) -> List[Paper]:
        """
        Search multiple queries and combine results (deduplicated).

        Args:
            queries: List of search queries
            papers_per_query: How many papers to fetch per query

        Returns:
            Combined list of unique papers
        """
        all_papers = []
        seen_ids = set()

        for query in queries:
            print(f"🔍 Searching: {query}")
            papers = self.search_papers(query, limit=papers_per_query)

            # Deduplicate by paper ID
            for paper in papers:
                if paper["paper_id"] not in seen_ids:
                    all_papers.append(paper)
                    seen_ids.add(paper["paper_id"])

        print(f"✓ Found {len(all_papers)} unique papers across {len(queries)} queries")
        return all_papers


# ==============================================================================
# TESTING / EXAMPLE USAGE
# ==============================================================================

if __name__ == "__main__":
    # Test the retriever
    retriever = PaperRetriever()

    print("Testing paper retrieval...")
    papers = retriever.search_papers("attention mechanism neural networks", limit=3)

    print(f"\nFound {len(papers)} papers:\n")
    for i, paper in enumerate(papers, 1):
        print(f"{i}. {paper['title']}")
        print(f"   Authors: {', '.join(paper['authors'][:3])}")
        print(f"   Year: {paper['year']} | Citations: {paper['citation_count']}")
        print(f"   Abstract: {paper['abstract'][:150]}...")
        print()
