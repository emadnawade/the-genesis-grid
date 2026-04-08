import wikipediaapi

def synthesize_research(topic):
    print(f"[RESEARCHER] Initiating scrape for topic: {topic}")
    
    # We must provide a User-Agent to comply with Wikipedia API rules
    wiki_wiki = wikipediaapi.Wikipedia(
        user_agent='GenesisGrid/1.0 (https://github.com/TheGenesisGrid)',
        language='en',
        extract_format=wikipediaapi.ExtractFormat.WIKI
    )
    
    page = wiki_wiki.page(topic)
    
    if not page.exists():
        return f"Research failed. No verified public data found for topic: {topic}"
        
    summary = page.summary
    
    print(f"[RESEARCHER] Successfully synthesized {len(summary)} characters of data.")
    return summary
