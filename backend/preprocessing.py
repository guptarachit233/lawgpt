import re

def clean_text(text):
    """ 
    clean legal text by removing unwanted characters, extra spaces, and normalizing the text.
    """
    if not text:
        return ""
    
    #normalize whitespace and repeated spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    #remove leading and trailing punctuation
    text = text.strip()
    
    return text