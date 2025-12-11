import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import sys
from colorama import init, Fore, Style

# Initialize colorama for colored terminal output
# Inizializza colorama per output colorato nel terminale
init(autoreset=True)

class SEOAnalyzer:
    def __init__(self, url):
        self.url = url
        self.soup = None
        self.domain = urlparse(url).netloc

    def fetch_page(self):
        """
        Fetches the HTML content of the page.
        Recupera il contenuto HTML della pagina.
        """
        try:
            print(f"{Fore.CYAN}Fetching {self.url}...")
            headers = {
                'User-Agent': 'Mozilla/5.0 (compatible; SEOAnalyzer/1.0; +http://yourwebsite.com)'
            }
            response = requests.get(self.url, headers=headers, timeout=10)
            response.raise_for_status()
            self.soup = BeautifulSoup(response.content, 'html.parser')
            print(f"{Fore.GREEN}Successfully fetched page.")
            return True
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}Error fetching page: {e}")
            return False

    def analyze_title(self):
        """
        Analyzes the <title> tag.
        Analizza il tag <title>.
        """
        title = self.soup.find('title')
        print(f"\n{Style.BRIGHT}--- Title Analysis ---")
        if title:
            title_text = title.get_text().strip()
            length = len(title_text)
            print(f"Title: {title_text}")
            print(f"Length: {length} characters")
            
            if 30 <= length <= 60:
                print(f"{Fore.GREEN}✔ Length is optimal (30-60 chars).")
            else:
                print(f"{Fore.YELLOW}⚠ Length could be improved (optimal: 30-60 chars).")
        else:
            print(f"{Fore.RED}✘ No title tag found!")

    def analyze_meta_description(self):
        """
        Analyzes the meta description.
        Analizza la meta description.
        """
        print(f"\n{Style.BRIGHT}--- Meta Description Analysis ---")
        meta_desc = self.soup.find('meta', attrs={'name': 'description'})
        if meta_desc and meta_desc.get('content'):
            content = meta_desc.get('content').strip()
            length = len(content)
            print(f"Description: {content}")
            print(f"Length: {length} characters")

            if 120 <= length <= 160:
                print(f"{Fore.GREEN}✔ Length is optimal (120-160 chars).")
            else:
                print(f"{Fore.YELLOW}⚠ Length could be improved (optimal: 120-160 chars).")
        else:
            print(f"{Fore.RED}✘ No meta description found!")

    def analyze_headings(self):
        """
        Analyzes H1 tags.
        Analizza i tag H1.
        """
        print(f"\n{Style.BRIGHT}--- Heading Analysis ---")
        h1_tags = self.soup.find_all('h1')
        count = len(h1_tags)
        
        print(f"Found {count} H1 tag(s).")
        
        if count == 1:
            print(f"{Fore.GREEN}✔ Perfect! Only one H1 tag found.")
            print(f"Content: {h1_tags[0].get_text().strip()}")
        elif count == 0:
            print(f"{Fore.RED}✘ No H1 tag found. This is bad for SEO.")
        else:
            print(f"{Fore.YELLOW}⚠ Multiple H1 tags found. It is recommended to have only one main H1.")

    def analyze_images(self):
        """
        Analyzes images for ALT attributes.
        Analizza le immagini per gli attributi ALT.
        """
        print(f"\n{Style.BRIGHT}--- Image Analysis ---")
        images = self.soup.find_all('img')
        total_images = len(images)
        missing_alt = 0

        for img in images:
            if not img.get('alt'):
                missing_alt += 1
        
        print(f"Total Images: {total_images}")
        if missing_alt == 0:
            print(f"{Fore.GREEN}✔ All images have ALT attributes.")
        else:
            print(f"{Fore.RED}✘ {missing_alt} images differ missing ALT attribute.")

    def analyze(self):
        if self.fetch_page():
            self.analyze_title()
            self.analyze_meta_description()
            self.analyze_headings()
            self.analyze_images()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    else:
        target_url = input("Enter URL to analyze: ")

    if not target_url.startswith('http'):
        target_url = 'https://' + target_url

    analyzer = SEOAnalyzer(target_url)
    analyzer.analyze()
