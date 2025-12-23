import requests
from bs4 import BeautifulSoup
import sys
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def analyze_website_content(url):
    """
    Fetches website content and scores it based on the Probiotics Identification Framework.
    """
    try:
        print(f"Fetching {url}...")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Referer': 'https://www.google.com/'
        }
        # verify=False is used to bypass SSL errors for scraping purposes
        response = requests.get(url, headers=headers, timeout=15, verify=False)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        # Extract meaningful text only (titles, paragraphs, list items)
        # We join into a single lowercase string for easy keyword searching
        text_content = " ".join([p.get_text() for p in soup.find_all(['h1', 'h2', 'h3', 'p', 'li', 'meta'])]).lower()
        
        return text_content
    except Exception as e:
        print(f"Error fetching website: {e}")
        return None

def calculate_score(text):
    """
    Calculates the detailed score based on positive and negative signals.
    """
    score = 0
    signals_found = []

    # --- SCORING MODEL (As defined in Task 2 Report) ---
    
    # 1. High Value Positive Keywords (+3)
    high_value_keywords = ["probiotic", "prebiotic", "synbiotic", "biotic"]
    for kw in high_value_keywords:
        if kw in text:
            score += 3
            signals_found.append(f"[+3] Found core term: '{kw}'")

    # 2. Scientific Terms (+2)
    scientific_keywords = ["lactobacillus", "bifidobacterium", "strain", "cfu", "microbiome", "gut flora"]
    for kw in scientific_keywords:
        if kw in text:
            score += 2
            signals_found.append(f"[+2] Found scientific term: '{kw}'")

    # 3. Contextual Positive Keywords (+1)
    context_keywords = ["pharma", "nutraceutical", "dietary supplement", "health"]
    for kw in context_keywords:
        if kw in text:
            score += 1
            signals_found.append(f"[+1] Found context term: '{kw}'")

    # 4. Irrelevant Industries (-5)
    negative_industries = ["education", "school", "software", "automotive", "marketing agency", "real estate"]
    for kw in negative_industries:
        if kw in text:
            score -= 5
            signals_found.append(f"[-5] Found negative industry: '{kw}'")

    # 5. Irrelevant Context (-2)
    negative_context = ["curriculum", "student", "class", "course"]
    for kw in negative_context:
        if kw in text:
            score -= 2
            signals_found.append(f"[-2] Found negative context: '{kw}'")

    return score, signals_found

def classify_company(score):
    """
    Maps final score to classification category.
    """
    if score > 5:
        return "Probiotics-focused"
    elif 1 <= score <= 5:
        return "Probiotics-adjacent"
    else:
        return "Not relevant"

def main():
    target_url = "https://deepthought.education/"
    
    print("-" * 50)
    print(f"Starting Analysis for: {target_url}")
    print("-" * 50)

    content = analyze_website_content(target_url)
    
    if not content:
        print("Analysis failed due to connection error.")
        return

    score, signals = calculate_score(content)
    classification = classify_company(score)

    print("\n--- SIGNAL EVIDENCE ---")
    if not signals:
        print("No specific signals found.")
    else:
        for signal in signals:
            print(signal)
            
    print("\n" + "=" * 50)
    print(f"FINAL SCORE: {score}")
    print(f"CLASSIFICATION: {classification}")
    print("=" * 50)

if __name__ == "__main__":
    main()
