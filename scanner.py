import requests
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin


def fetch_page(url):
    try:
        start = time.time()
        response = requests.get(url, timeout=10, headers={
            'User-Agent': 'Mozilla/5.0 QAScout/1.0'
        })
        load_time = round(time.time() - start, 2)
        return response, load_time
    except requests.exceptions.RequestException as e:
        return None, None


def check_broken_links(soup, base_url):
    broken = []
    all_links = soup.find_all('a', href=True)
    for a in all_links[:20]:
        full_url = urljoin(base_url, a['href'])
        if not full_url.startswith('http'):
            continue
        try:
            r = requests.head(full_url, timeout=5, allow_redirects=True, headers={
                'User-Agent': 'Mozilla/5.0 QAScout/1.0'
            })
            if r.status_code >= 400:
                broken.append({'url': full_url, 'status': r.status_code})
        except:
            broken.append({'url': full_url, 'status': 'Timeout/Error'})
    return broken, len(all_links)


def check_images(soup):
    images = soup.find_all('img')
    missing_alt = [img.get('src', 'unknown') for img in images if not img.get('alt')]
    return len(images), missing_alt


def check_meta(soup):
    title = soup.find('title')
    desc = soup.find('meta', attrs={'name': 'description'})
    return {
        'title': title.text.strip() if title else None,
        'description': desc['content'].strip() if desc and desc.get('content') else None
    }


def detect_elements(soup):
    return {
        'has_search': bool(
            soup.find('input', attrs={'type': 'search'}) or
            soup.find('input', attrs={'placeholder': lambda x: x and 'search' in x.lower()})
        ),
        'has_login_form': bool(soup.find('input', attrs={'type': 'password'})),
        'has_forms': len(soup.find_all('form')),
        'has_images': len(soup.find_all('img')),
        'has_videos': len(soup.find_all('video')),
        'has_nav': bool(soup.find('nav')),
        'has_footer': bool(soup.find('footer')),
        'has_buttons': len(soup.find_all('button')),
        'has_tables': len(soup.find_all('table')),
        'has_inputs': len(soup.find_all('input')),
    }


def run_scan(url):
    response, load_time = fetch_page(url)
    if not response:
        return None

    from bs4 import BeautifulSoup
    soup = BeautifulSoup(response.text, 'html.parser')

    broken_links, total_links = check_broken_links(soup, url)
    total_images, missing_alt = check_images(soup)
    meta = check_meta(soup)
    elements = detect_elements(soup)

    return {
        'url': url,
        'status_code': response.status_code,
        'load_time': load_time,
        'broken_links': broken_links,
        'total_links': total_links,
        'total_images': total_images,
        'missing_alt': missing_alt,
        'meta': meta,
        'elements': elements
    }