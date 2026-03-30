import duckduckgo_search
import os
import sys
import logging
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parameters import SystemParameters


logger = logging.getLogger("tools.researcher_web")

def _filter_results(results:list) -> list:
    filtered = []
    for result in results:
        body = result.get('body', '')
    
    if len(body) < SystemParameters.Search.MIN_BODY_LENGTH)
        
