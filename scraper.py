from playwright.sync_api import sync_playwright, Page, TimeoutError
import json


#defining a class that can be reusable 
class Scraper:
    def __init__(self, page: Page):  #it is a constructor that automatically calls when we create a scraper object
        self.page = page

    #method that navigates to a targeted website 
    def navigate(self):
        try:
            # navigate to ekantipur.com wait for content to laod and timeout = 60 seconds
            self.page.goto("https://ekantipur.com", wait_until="domcontentloaded",timeout=60000)
            self.page.wait_for_timeout(4000) # its wait for 4 secs for further steps
            print("Homepage loaded successfully")

        except TimeoutError:
            print("ERROR: Page took too long to load")

        except Exception as e:
            print(f"ERROR: Could not load homepage → {e}")

    # Methods to close the advertisement if it appears
    def skip_popup(self):
        try:
            #finds the skip button in webpage
            skip_button = self.page.query_selector("button.inter")

            if skip_button:
                skip_button.click() #clicks the skip button
                self.page.wait_for_timeout(1000)
                print("Popup skipped")
            else:
                print("No popup found — continuing")

        except Exception as e:
            print(f"ERROR: Could not skip popup → {e}")

    #Methods to open the entertainment nav
    def open_entertainment(self):
        
        try:
        #Directly navigate to entertainment nav
            self.page.goto(
                "https://ekantipur.com/entertainment",
                wait_until="domcontentloaded",
                timeout=60000
            )
            self.page.wait_for_timeout(3000)
            print("Entertainment page loaded Successfully")
            print("URL:", self.page.url)   # confirm we are on right page

        except TimeoutError:
            print("ERROR: Entertainment page took too long")

        except Exception as e:
            print(f"ERROR: {e}")

    # Method to scrape five articles from the entertainment page
    def scrape(self, limit=5):
        all_articles = [] #list to store all scraped data from articles 

        #wait for content to laod on page
        self.page.wait_for_selector('div.category-wrapper', timeout=10000)

        #getin the all article in cards
        cards = self.page.query_selector_all('div.category-wrapper > div.category')
        print(f"Found {len(cards)} articles to scrape")
        
        #Looping through each data in cards
        for index, card in enumerate(cards[:limit]):
            try:
                print(f"\n--- Scraping article {index + 1} of {limit} ---")

                #extracting the title from news article
                title_el  = card.query_selector('div.category-description > h2 > a')
                title     = title_el.inner_text().strip() if title_el else ""
                
                #extracting the href and get category from url path
                href      = title_el.get_attribute('href') if title_el else ""
                category  = href.split('/')[3] if href else "entertainment"

                #extracting author name
                author_el = card.query_selector('div.author-name a')
                author    = author_el.inner_text().strip() if author_el else ""

                # extract image URL
                image_el  = card.query_selector('div.category-image img')
                image     = ""
                if image_el:
                    image = image_el.get_attribute('src') or image_el.get_attribute('data-src') or ""

                #Stored data in dictionary
                data = {
                    'title'   : title,
                    'category': category,
                    'author'  : author,
                    'image'   : image,
                }
                
                # print scraped data
                print("The scraped data are:\n")
                print(f"  Title    : {title}")
                print(f"  Category : {category}")
                print(f"  Author   : {author}")
                print(f"  Image    : {image[:70]}")

                # Add article data to the list
                all_articles.append(data)

            except Exception as e:
                print(f"Error on article {index + 1}: {e}")
                continue

      
        print(f"\nDone — {len(all_articles)} articles scraped")
        print(f"Saved to output.json")
        return all_articles


    def navigate_to_cartoon(self):
        try:
            self.page.goto(
                "https://ekantipur.com/cartoon",
                wait_until="domcontentloaded",
                timeout=60000
            )
            self.page.wait_for_timeout(3000)
            print("Cartoon page loaded")
        except Exception as e:
            print(f"ERROR: {e}")

    def scrape_cartoon(self):
        try:
            # Wait for cartoon section to load
            self.page.wait_for_selector('div.cartoon-wrapper', timeout=10000)

            card = self.page.query_selector('div.cartoon-wrapper')

            # --- IMAGE ---
            # src is directly on the img tag
            image_el = card.query_selector('div.cartoon-image img')
            image = image_el.get_attribute('src') if image_el else ""

            # --- TITLE ---
            # alt attribute on img contains the title e.g "गजब छ बा"
            title = image_el.get_attribute('alt') if image_el else ""

            author   = "Unknown"  #Suthor name not found 
           
            data = {
                'title' : title,
                'author': author,
                'image' : image,
            }

            print(f"\n Cartoon of the Day")
            print(f"  Title  : {title}")
            print(f"  Author : {author}")
            print(f"  Image  : {image[:80]}")


            return data

        except Exception as e:
            print(f"ERROR: {e}")
            return None

def main():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()

            scraper = Scraper(page)
            scraper.navigate()
            scraper.skip_popup()
            

            # --- Scrape articles ---
            scraper.open_entertainment()
            articles = scraper.scrape()          # returns all_articles list

            # --- Scrape cartoon ---
            scraper.navigate_to_cartoon()
            cartoon = scraper.scrape_cartoon()   # returns cartoon dict

            # "Finally we combine articles and cartoon into one dictionary and save everything to output.json."
            # --- Combine both into one dict ---
            combined = {
                'articles': articles,            # list of 5 articles
                'cartoon' : cartoon,             # single cartoon dict
            }

            # --- Save combined to one JSON file ---
            with open('output.json', 'w', encoding='utf-8') as f:
                json.dump(combined, f, ensure_ascii=False, indent=4)
            print("\n Both saved to output.json")


            page.wait_for_timeout(4000)
            browser.close()
            print("Browser closed")

    except Exception as e:
        print(f"ERROR: Something went wrong in main → {e}")


if __name__ == "__main__":
    main()